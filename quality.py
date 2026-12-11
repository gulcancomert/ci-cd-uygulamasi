from argparse import ArgumentParser


def defect_rate(inspected: int, defective: int) -> float:
    """Return the percentage of inspected parts that are defective."""
    if inspected <= 0:
        raise ValueError("Kontrol edilen parça sayısı pozitif olmalı.")
    if not 0 <= defective <= inspected:
        raise ValueError("Hatalı parça sayısı 0 ile kontrol edilen sayı arasında olmalı.")
    return defective / inspected * 100


def main() -> None:
    parser = ArgumentParser(description="Hatalı parça oranını hesapla.")
    parser.add_argument("inspected", type=int, help="Kontrol edilen parça sayısı")
    parser.add_argument("defective", type=int, help="Hatalı parça sayısı")
    args = parser.parse_args()

    try:
        rate = defect_rate(args.inspected, args.defective)
    except ValueError as error:
        parser.error(str(error))
    print(f"Hatalı parça oranı: %{rate:.2f}")


if __name__ == "__main__":
    main()
