from PIL import Image
import os
import time
import multiprocessing
import glob


def process_image(src_path):
    os.makedirs("processed", exist_ok=True)

    img = Image.open(src_path)
    img = img.rotate(-90, expand=True)
    img = img.resize((800, 600), Image.LANCZOS)
    img = img.convert("L")

    filename = os.path.basename(src_path)
    out_path = os.path.join("processed", f"out_{filename}")
    img.save(out_path)
    return out_path


def run_sequential(paths):
    print("\nПоследовательный режим")
    start = time.time()
    results = [process_image(p) for p in paths]
    elapsed = time.time() - start
    for r in results:
        print(f"{r}")
    print(f"  Время выполнения : {elapsed:.3f} сек")
    return elapsed


def run_parallel(paths, workers=4):
    print(f"\nПараллельный режим (Pool, workers={workers})")
    start = time.time()
    with multiprocessing.Pool(workers) as pool:
        results = pool.map(process_image, paths)
    elapsed = time.time() - start
    for r in results:
        print(f"{r}")
    print(f"  Время выполнения : {elapsed:.3f} сек")
    return elapsed


if __name__ == "__main__":
    image_paths = sorted(glob.glob("images/*.jpg"))

    if not image_paths:
        print("Папка images пуста или не найдена.")
        exit(1)

    print(f"Найдено фотографий: {len(image_paths)}")
    for p in image_paths:
        print(f"  {p}")

    t_seq = run_sequential(image_paths)
    t_par = run_parallel(image_paths, workers=4)

    print("\nИтог")
    print(f"  Последовательно : {t_seq:.3f} сек")
    print(f"  Параллельно     : {t_par:.3f} сек")
    speedup = t_seq / t_par if t_par > 0 else 0
    print(f"  Ускорение       : x{speedup:.2f}")
    print("\n  Готовые файлы находятся в папке processed/")

