import numpy as np

with open("2026-03.txt", "r") as f:
    input = f.read()

map = np.array([list(zeile) for zeile in input.splitlines()])
print(map)

squares = 0

for ix in range(map.shape[0]):
    for iy in range(map.shape[1]):
        if map[ix,iy] == "#":
            submap = map[iy:,ix:]
            for jx in range(submap.shape[1]):
                try:
                    if submap[0,jx] == "#" and submap[jx,0] == "#" and submap[jx,jx] == "#":
                        squares += 1
                except: continue

squares2 = 0

for iy, ix in np.ndindex(map.shape):
    if map[iy, ix] == "#":
        submap = map[iy:,ix:]
        # print("Neue submap:", submap)
        for jy, jx in np.ndindex(submap.shape):
            if jy-jx <= 0:
                continue
            if submap[jy,jx] == "#":
                try:
                    if submap[jx,jy] == "#" and submap[max(jx,jy),max(jx,jy)] == "#":
                        squares2 += 1
                except: continue
    # print(map[iy, ix])

print(squares, squares2)