#
# shrinks pngs for the zip: an 8-bit rgba png becomes a palette png of at most
# 64 colors with alpha, about a third of the size. images with that few colors
# come out exact; others (anti-aliased edges, gradients) are quantized, which on
# flat outlined icons like Data/daily is not visible: compared side by side with
# the originals, 64 colors could not be told apart from 256, and 256 only saves
# a quarter less.
#
#   python scripts/pngshrink.py Data/daily/1/*.png     shrink these files in place
#   python scripts/pngshrink.py --colors 256 a.png     keep more colors, for
#                                                      gradients or painted art
#
# daily_icons.py runs it on every icon it writes. a png that is already a
# palette png, or that would not get smaller, is left as it is, so running it
# twice is harmless. pure python, as no image library is installed here.
#

import argparse
import struct
import zlib
from pathlib import Path

def read_rgba(data):
    # (width, height, rows of rgba bytes) for an 8-bit rgb or rgba png, else None
    width, height = struct.unpack(">II", data[16:24])
    depth, kind, interlace = data[24], data[25], data[28]
    if depth != 8 or kind not in (2, 6) or interlace:
        return None
    bpp = 4 if kind == 6 else 3
    chunks, pos = b"", 8
    while pos < len(data):
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        if data[pos + 4:pos + 8] == b"IDAT":
            chunks += data[pos + 8:pos + 8 + length]
        pos += 12 + length
    raw = zlib.decompress(chunks)
    stride = width * bpp
    previous = bytearray(stride)
    rows, offset = [], 0
    for _ in range(height):
        kind_ = raw[offset]
        row = bytearray(raw[offset + 1:offset + 1 + stride])
        offset += 1 + stride
        if kind_ == 1:
            for x in range(bpp, stride):
                row[x] = (row[x] + row[x - bpp]) & 255
        elif kind_ == 2:
            for x in range(stride):
                row[x] = (row[x] + previous[x]) & 255
        elif kind_ == 3:
            for x in range(stride):
                a = row[x - bpp] if x >= bpp else 0
                row[x] = (row[x] + ((a + previous[x]) >> 1)) & 255
        elif kind_ == 4:
            for x in range(stride):
                a = row[x - bpp] if x >= bpp else 0
                b = previous[x]
                c = previous[x - bpp] if x >= bpp else 0
                pa, pb, pc = abs(b - c), abs(a - c), abs(a + b - 2 * c)
                row[x] = (row[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        previous = row
        if bpp == 3:
            row = bytearray(b"".join(bytes(row[x:x + 3]) + b"\xff" for x in range(0, stride, 3)))
        rows.append(bytes(row))
    return width, height, rows

def premultiplied(color):
    # colors are compared with their alpha applied, so a nearly transparent edge
    # pixel counts for little whatever its rgb
    r, g, b, a = color
    return (r * a / 255, g * a / 255, b * a / 255, a)

def box_stats(box):
    # (total weight, weighted mean, per-channel weighted sum of squared errors)
    total = sum(count for _, count in box)
    mean = [sum(p[i] * count for p, count in box) / total for i in range(4)]
    errors = [sum((p[i] - mean[i]) ** 2 * count for p, count in box) for i in range(4)]
    return total, mean, errors

def median_cut(points, limit):
    # points: [(premultiplied color, pixel count)]. splits the box with the most
    # error along its worst channel at the weighted median, until `limit` boxes;
    # returns each box's weighted mean
    boxes = [(box_stats(points), points)]
    while len(boxes) < limit:
        worst = max(range(len(boxes)), key=lambda i: sum(boxes[i][0][2]) if len(boxes[i][1]) > 1 else -1)
        (total, _, errors), box = boxes[worst]
        if len(box) < 2:
            break
        channel = errors.index(max(errors))
        box = sorted(box, key=lambda point: point[0][channel])
        seen, cut = 0, 1
        for i, (_, count) in enumerate(box[:-1]):
            seen += count
            cut = i + 1
            if seen >= total / 2:
                break
        boxes[worst:worst + 1] = [(box_stats(box[:cut]), box[:cut]), (box_stats(box[cut:]), box[cut:])]
    return [stats[1] for stats, _ in boxes]

def nearest(point, palette):
    best, best_distance = 0, float("inf")
    for i, entry in enumerate(palette):
        distance = ((point[0] - entry[0]) ** 2 + (point[1] - entry[1]) ** 2
                    + (point[2] - entry[2]) ** 2 + (point[3] - entry[3]) ** 2)
        if distance < best_distance:
            best, best_distance = i, distance
    return best

colors = 64

def quantize(counts, limit=colors):
    # counts: {rgba bytes: pixel count}, fully transparent ones already merged
    # into b"\0\0\0\0". returns (palette of rgba tuples, {rgba bytes: index})
    if len(counts) <= limit:
        palette = [tuple(color) for color in counts]
        return palette, {color: i for i, color in enumerate(counts)}
    clear = b"\0\0\0\0" in counts
    points = {color: premultiplied(color) for color in counts if color != b"\0\0\0\0"}
    means = median_cut([(points[color], counts[color]) for color in points], limit - clear)
    # two rounds of moving each entry to the mean of the colors it ended up with
    for _ in range(2):
        index = {color: nearest(point, means) for color, point in points.items()}
        sums = [[0, 0, 0, 0, 0] for _ in means]
        for color, i in index.items():
            weight = counts[color]
            for channel in range(4):
                sums[i][channel] += points[color][channel] * weight
            sums[i][4] += weight
        means = [[s[c] / s[4] for c in range(4)] if s[4] else means[i] for i, s in enumerate(sums)]
    index = {color: nearest(point, means) for color, point in points.items()}
    palette = []
    for r, g, b, a in means:
        unmultiply = 255 / a if a else 0
        palette.append(tuple(min(255, max(0, round(v))) for v in (r * unmultiply, g * unmultiply, b * unmultiply, a)))
    if clear:
        index[b"\0\0\0\0"] = len(palette)
        palette.append((0, 0, 0, 0))
    return palette, index

def chunk(kind, body):
    return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

def palette_png(width, height, rows, limit=colors):
    counts = {}
    rows = [[b"\0\0\0\0" if row[x + 3] == 0 else row[x:x + 4] for x in range(0, width * 4, 4)] for row in rows]
    for row in rows:
        for color in row:
            counts[color] = counts.get(color, 0) + 1
    palette, index = quantize(counts, limit)
    # entries with alpha first, so the tRNS chunk stops at the last of them
    order = sorted(range(len(palette)), key=lambda i: palette[i][3] == 255)
    position = {old: new for new, old in enumerate(order)}
    palette = [palette[i] for i in order]
    lookup = {color: position[i] for color, i in index.items()}
    translucent = sum(1 for entry in palette if entry[3] < 255)
    pixels = b"".join(b"\0" + bytes(lookup[color] for color in row) for row in rows)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, 8, 3, 0, 0, 0))
            + chunk(b"PLTE", b"".join(bytes(entry[:3]) for entry in palette))
            + (chunk(b"tRNS", bytes(entry[3] for entry in palette[:translucent])) if translucent else b"")
            + chunk(b"IDAT", zlib.compress(pixels, 9))
            + chunk(b"IEND", b""))

def shrink(png_path: Path, limit=colors):
    # rewrites png_path as a palette png; returns (old size, new size), or None
    # when it is left as it is
    data = Path(png_path).read_bytes()
    image = read_rgba(data)
    if image is None:
        return None
    shrunk = palette_png(*image, limit)
    if len(shrunk) >= len(data):
        return None
    Path(png_path).write_bytes(shrunk)
    return len(data), len(shrunk)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Shrink pngs in place into palette pngs.")
    parser.add_argument("--colors", type=int, default=colors, choices=range(2, 257), metavar="2..256",
                        help="most colors to keep (default %d)" % colors)
    parser.add_argument("files", nargs="+")
    arguments = parser.parse_args()
    before = after = 0
    for name in arguments.files:
        sizes = shrink(Path(name), arguments.colors)
        if sizes:
            before, after = before + sizes[0], after + sizes[1]
            print("%s: %d -> %d bytes" % (name, *sizes))
        else:
            print("%s: left as it is" % name)
    if before:
        print("total: %d -> %d bytes (%d%%)" % (before, after, 100 * after // before))
