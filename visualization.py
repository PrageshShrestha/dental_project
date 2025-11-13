# save as visualize_tooth_network.py and run with python
import json, math
import networkx as nx
import matplotlib.pyplot as plt
from pyvis.network import Network


detections_json = [
    {
        "bbox": [
            1128.8634033203125,
            994.6593017578125,
            242.72894287109375,
            404.49041748046875
        ],
        "class_id": 6,
        "class_name": "17",
        "confidence": 0.8259870409965515
    },
    {
        "bbox": [
            2986.76806640625,
            1536.7431640625,
            288.317626953125,
            445.6064453125
        ],
        "class_id": 21,
        "class_name": "36",
        "confidence": 0.8027120232582092
    },
    {
        "bbox": [
            1511.720947265625,
            1069.1021728515625,
            159.2919921875,
            415.25360107421875
        ],
        "class_id": 4,
        "class_name": "15",
        "confidence": 0.7980179190635681
    },
    {
        "bbox": [
            879.899658203125,
            1340.552734375,
            331.58551025390625,
            269.102783203125
        ],
        "class_id": 31,
        "class_name": "48",
        "confidence": 0.7635953426361084
    },
    {
        "bbox": [
            1647.52099609375,
            1045.64599609375,
            189.8988037109375,
            460.85113525390625
        ],
        "class_id": 3,
        "class_name": "14",
        "confidence": 0.72322016954422
    },
    {
        "bbox": [
            2555.02197265625,
            1039.702880859375,
            168.677001953125,
            476.9151611328125
        ],
        "class_id": 10,
        "class_name": "23",
        "confidence": 0.7223699688911438
    },
    {
        "bbox": [
            1938.86279296875,
            1062.22265625,
            137.69580078125,
            421.8309326171875
        ],
        "class_id": 1,
        "class_name": "12",
        "confidence": 0.7165621519088745
    },
    {
        "bbox": [
            2235.81103515625,
            1046.3336181640625,
            173.067138671875,
            506.29534912109375
        ],
        "class_id": 0,
        "class_name": "11",
        "confidence": 0.6979694962501526
    },
    {
        "bbox": [
            3006.830810546875,
            1041.6029052734375,
            223.98583984375,
            406.910888671875
        ],
        "class_id": 13,
        "class_name": "26",
        "confidence": 0.6905847787857056
    },
    {
        "bbox": [
            2766.670166015625,
            1581.470703125,
            200.33837890625,
            452.6614990234375
        ],
        "class_id": 20,
        "class_name": "35",
        "confidence": 0.6816751956939697
    },
    {
        "bbox": [
            1117.86474609375,
            1451.7664794921875,
            307.401611328125,
            389.044921875
        ],
        "class_id": 30,
        "class_name": "47",
        "confidence": 0.6764541864395142
    },
    {
        "bbox": [
            1782.8466796875,
            1008.3003540039062,
            182.6297607421875,
            536.8109130859375
        ],
        "class_id": 2,
        "class_name": "13",
        "confidence": 0.6605971455574036
    },
    {
        "bbox": [
            3219.18603515625,
            1007.7819213867188,
            199.635009765625,
            414.4586181640625
        ],
        "class_id": 6,
        "class_name": "17",
        "confidence": 0.6575910449028015
    },
    {
        "bbox": [
            1845.937255859375,
            1611.39111328125,
            164.5289306640625,
            485.5767822265625
        ],
        "class_id": 26,
        "class_name": "43",
        "confidence": 0.6452375650405884
    },
    {
        "bbox": [
            2830.6484375,
            1044.7021484375,
            175.847900390625,
            453.71136474609375
        ],
        "class_id": 12,
        "class_name": "25",
        "confidence": 0.6354080438613892
    },
    {
        "bbox": [
            2198.968505859375,
            1582.3834228515625,
            121.0419921875,
            416.348876953125
        ],
        "class_id": 16,
        "class_name": "31",
        "confidence": 0.6262339949607849
    },
    {
        "bbox": [
            2071.425048828125,
            1035.546630859375,
            171.88427734375,
            498.29925537109375
        ],
        "class_id": 0,
        "class_name": "11",
        "confidence": 0.61274653673172
    },
    {
        "bbox": [
            1985.355224609375,
            1577.8809814453125,
            132.3958740234375,
            400.479248046875
        ],
        "class_id": 17,
        "class_name": "32",
        "confidence": 0.5950121283531189
    },
    {
        "bbox": [
            1559.89306640625,
            1576.319091796875,
            226.8912353515625,
            452.8468017578125
        ],
        "class_id": 28,
        "class_name": "45",
        "confidence": 0.5900476574897766
    },
    {
        "bbox": [
            1983.4346923828125,
            1580.2119140625,
            143.682373046875,
            411.40478515625
        ],
        "class_id": 25,
        "class_name": "42",
        "confidence": 0.5771656036376953
    },
    {
        "bbox": [
            1331.6904296875,
            1041.2178955078125,
            217.1265869140625,
            423.380859375
        ],
        "class_id": 5,
        "class_name": "16",
        "confidence": 0.5660660862922668
    },
    {
        "bbox": [
            2316.890625,
            1587.615234375,
            132.597412109375,
            399.1395263671875
        ],
        "class_id": 25,
        "class_name": "42",
        "confidence": 0.5630738735198975
    },
    {
        "bbox": [
            2450.4677734375,
            1605.93603515625,
            158.167236328125,
            446.5035400390625
        ],
        "class_id": 18,
        "class_name": "33",
        "confidence": 0.5484347343444824
    },
    {
        "bbox": [
            1554.06884765625,
            1578.030029296875,
            230.8642578125,
            442.6893310546875
        ],
        "class_id": 20,
        "class_name": "35",
        "confidence": 0.5422907471656799
    },
    {
        "bbox": [
            2689.2255859375,
            1056.9385986328125,
            188.478515625,
            425.02606201171875
        ],
        "class_id": 11,
        "class_name": "24",
        "confidence": 0.5391017198562622
    },
    {
        "bbox": [
            1939.975341796875,
            1055.803466796875,
            139.0911865234375,
            436.36541748046875
        ],
        "class_id": 9,
        "class_name": "22",
        "confidence": 0.507457435131073
    },
    {
        "bbox": [
            2397.85888671875,
            1058.431884765625,
            151.797119140625,
            434.54315185546875
        ],
        "class_id": 9,
        "class_name": "22",
        "confidence": 0.49528422951698303
    },
    {
        "bbox": [
            2236.66650390625,
            1054.6865234375,
            169.723876953125,
            486.7510986328125
        ],
        "class_id": 8,
        "class_name": "21",
        "confidence": 0.4817449748516083
    },
    {
        "bbox": [
            2603.481201171875,
            1594.244384765625,
            192.232421875,
            443.4503173828125
        ],
        "class_id": 19,
        "class_name": "34",
        "confidence": 0.47845980525016785
    },
    {
        "bbox": [
            1704.528076171875,
            1594.32080078125,
            189.2916259765625,
            460.4847412109375
        ],
        "class_id": 27,
        "class_name": "44",
        "confidence": 0.4463452994823456
    },
    {
        "bbox": [
            2095.595703125,
            1570.87158203125,
            119.825439453125,
            395.0926513671875
        ],
        "class_id": 24,
        "class_name": "41",
        "confidence": 0.43169650435447693
    },
    {
        "bbox": [
            3220.552978515625,
            1006.7664794921875,
            204.6767578125,
            418.14703369140625
        ],
        "class_id": 14,
        "class_name": "27",
        "confidence": 0.4164566099643707
    },
    {
        "bbox": [
            3005.816162109375,
            1031.1273193359375,
            221.51220703125,
            413.642822265625
        ],
        "class_id": 5,
        "class_name": "16",
        "confidence": 0.41141220927238464
    },
    {
        "bbox": [
            1347.707275390625,
            1543.56787109375,
            327.7198486328125,
            433.8033447265625
        ],
        "class_id": 29,
        "class_name": "46",
        "confidence": 0.39628714323043823
    },
    {
        "bbox": [
            3213.520263671875,
            1473.0528564453125,
            279.60009765625,
            397.210693359375
        ],
        "class_id": 22,
        "class_name": "37",
        "confidence": 0.394504576921463
    },
    {
        "bbox": [
            2204.17236328125,
            1574.97314453125,
            117.21533203125,
            408.2454833984375
        ],
        "class_id": 24,
        "class_name": "41",
        "confidence": 0.3758297264575958
    },
    {
        "bbox": [
            1350.323486328125,
            1542.8778076171875,
            322.2955322265625,
            436.55712890625
        ],
        "class_id": 21,
        "class_name": "36",
        "confidence": 0.31770607829093933
    },
    {
        "bbox": [
            983.86767578125,
            885.492919921875,
            276.12664794921875,
            326.27593994140625
        ],
        "class_id": 15,
        "class_name": "28",
        "confidence": 0.3007969260215759
    }
]  # <--- paste your full JSON array here (same as you provided)

G = nx.Graph()
def center_from_bbox(bbox):
    xc, yc, w, h = bbox
    return (float(xc), float(yc))

for i, det in enumerate(detections_json):
    cx, cy = center_from_bbox(det["bbox"])
    label = det["class_name"]
    node_id = f"{label}_{i}"
    G.add_node(node_id, label=label, x=cx, y=cy, confidence=det["confidence"], bbox=det["bbox"])

ys = [d["y"] for _, d in G.nodes(data=True)]
median_y = sorted(ys)[len(ys)//2]
upper = [(n, d) for n, d in G.nodes(data=True) if d["y"] < median_y]
lower = [(n, d) for n, d in G.nodes(data=True) if d["y"] >= median_y]

def connect_arch(nodes_list):
    sorted_nodes = sorted(nodes_list, key=lambda nd: nd[1]["x"])
    for a, b in zip(sorted_nodes, sorted_nodes[1:]):
        n1, d1 = a
        n2, d2 = b
        dist = math.hypot(d1["x"]-d2["x"], d1["y"]-d2["y"])
        G.add_edge(n1, n2, weight=dist)

connect_arch(upper)
connect_arch(lower)

for n, d in G.nodes(data=True):
    source_arch = "upper" if d["y"] < median_y else "lower"
    opposite = lower if source_arch == "upper" else upper
    target = None; best = float("inf")
    for on, od in opposite:
        dist = math.hypot(d["x"]-od["x"], d["y"]-od["y"])
        if dist < best:
            best = dist; target = on
    if target:
        G.add_edge(n, target, weight=best, across=True)

pos = {n: (d["x"], -d["y"]) for n, d in G.nodes(data=True)}

# static fallback
plt.figure(figsize=(12,8))
nx.draw_networkx_nodes(G, pos, node_size=200, node_color='C0')
nx.draw_networkx_edges(G, pos, alpha=0.6)
labels = {n: d['label'] for n,d in G.nodes(data=True)}
nx.draw_networkx_labels(G, pos, labels, font_size=8)
plt.title("Tooth detection graph (static fallback)")
plt.axis("off")
plt.tight_layout()
plt.savefig("tooth_network_static.png", dpi=150)

# interactive (requires pyvis)
try:
    net = Network(notebook=False, height="800px", width="100%", bgcolor="#111111", font_color="#ffffff", directed=False)

    net = Network(height="800px", width="100%", bgcolor="#111111", font_color="#ffffff")
    net.barnes_hut()
    for n, d in G.nodes(data=True):
        title = f"Tooth: {d['label']}<br>conf: {d['confidence']:.2f}<br>center: ({d['x']:.1f},{d['y']:.1f})"
        net.add_node(n, label=d['label'], title=title, x=d['x'], y=-d['y'], physics=False)
    for u, v, attrs in G.edges(data=True):
        width = 2 if attrs.get("across") else 1.2
        net.add_edge(u, v, value=width, title=f"dist: {attrs.get('weight',0):.1f}")
    net.set_options("""
    var options = {
      "nodes": {"font": {"size": 16}},
      "edges": {"smooth": false, "color":{"inherit":true}},
      "interaction": {"hover": true, "tooltipDelay": 100},
      "physics": {"enabled": true, "stabilization": {"iterations": 200}}
    }
    """)
    net.show("tooth_network.html", notebook = False)
    print("Interactive file saved as tooth_network.html")
except Exception as e:
    print("pyvis not available:", e)
