import os
import cv2

IMAGE_DIR = "selected_images"
OUTPUT_DIR = "unknown_animals"

PARTS = [
    ("nose", "鼻"),
    ("left_ear", "左耳"),
    ("right_ear", "右耳"),
]

image_paths = []

for root, dirs, files in os.walk(IMAGE_DIR):
    for file in files:
        if file.lower().endswith((".jpg", ".jpeg", ".png")):
            image_paths.append(os.path.join(root, file))

print("見つかった画像数:", len(image_paths))

for image_path in image_paths:
    image_file = os.path.basename(image_path)
    image_name = os.path.splitext(image_file)[0]
    breed_name = os.path.basename(os.path.dirname(image_path))

    save_dir = os.path.join(OUTPUT_DIR, breed_name, image_name)
    os.makedirs(save_dir, exist_ok=True)

    img = cv2.imread(image_path)

    if img is None:
        print("読み込み失敗:", image_path)
        continue

    print("\n====================")
    print("現在:", image_file)
    print("ドラッグで範囲選択 → Enterで確定")
    print("Cキーでキャンセル、ESCで終了")
    print("====================")

    for part_key, part_jp in PARTS:
        print(f"{part_jp} を選択してください")

        roi = cv2.selectROI(
            f"{image_file} - {part_jp}",
            img,
            showCrosshair=True,
            fromCenter=False
        )

        cv2.destroyWindow(f"{image_file} - {part_jp}")

        x, y, w, h = roi

        if w == 0 or h == 0:
            print(f"{part_jp} はスキップ")
            continue

        cropped = img[y:y+h, x:x+w]

        save_path = os.path.join(
            save_dir,
            f"{image_name}_{part_key}.png"
        )

        cv2.imwrite(save_path, cropped)
        print("保存:", save_path)

print("\n完了")
