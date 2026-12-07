import os

INPUT_LOG = "app.log"
ERROR_LOG = "Error.log"
VALID_TYPES = {"ERROR", "INFO", "WARNING"}


class InvalidLogTypeError(Exception):
    """اکسپشن برای نوع لاگ نامعتبر"""
    pass


def parse_log_file(path):
    """
    فایل لاگ را می‌خواند و لیستی از دیکشنری‌ها برمی‌گرداند.
    اگر type غیرمجاز بود، InvalidLogTypeError ریلیز می‌شود.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(f"فایل {path} پیدا نشد.")

    records = []
    with open(path, "r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            line = line.strip()
            if not line:
                continue

            parts = line.split("/", 3)
            if len(parts) != 4:
                raise ValueError(
                    f"خط {line_no} ساختار معتبر ندارد: {line!r}"
                )

            date, time_, type_, message = parts
            type_upper = type_.strip().upper()

            if type_upper not in VALID_TYPES:
                raise InvalidLogTypeError(
                    f"نوع لاگ نامعتبر در خط {line_no}: '{type_}' "
                    f"(مجاز: {', '.join(sorted(VALID_TYPES))})"
                )

            records.append({
                "date": date.strip(),
                "time": time_.strip(),
                "type": type_upper,
                "message": message.strip(),
                "line_no": line_no,
            })

    return records


def save_errors(records, out_path=ERROR_LOG):
    """همه رکوردهای ERROR را در فایل جداگانه ذخیره می‌کند."""
    errors = [r for r in records if r["type"] == "ERROR"]
    with open(out_path, "w", encoding="utf-8") as f:
        for r in errors:
            f.write(f"{r['date']}/{r['time']}/{r['type']}/{r['message']}\n")
    print(f"✅ {len(errors)} خطا در فایل '{out_path}' ذخیره شد.")


def count_logs_by_type_on_date(records, target_date):
    """برای یک تاریخ مشخص، تعداد هر نوع لاگ را برمی‌گرداند."""
    counts = {t: 0 for t in VALID_TYPES}
    for r in records:
        if r["date"] == target_date:
            counts[r["type"]] += 1
    return counts


def day_with_most_errors(records):
    """تاریخی که بیشترین تعداد ERROR را دارد برمی‌گرداند."""
    error_counts = {}
    for r in records:
        if r["type"] == "ERROR":
            error_counts[r["date"]] = error_counts.get(r["date"], 0) + 1

    if not error_counts:
        return None, 0

    max_day = max(error_counts, key=error_counts.get)
    return max_day, error_counts[max_day]


def main():
    try:
        records = parse_log_file(INPUT_LOG)
    except InvalidLogTypeError as e:
        print(f"❌ خطای نوع لاگ: {e}")
        return
    except (FileNotFoundError, ValueError) as e:
        print(f"❌ خطا: {e}")
        return

    print(f"📥 {len(records)} رکورد از فایل خوانده شد.")

    # 1) ذخیره خطاها در Error.log
    save_errors(records)

    # 2) شمارش لاگ‌ها بر اساس نوع در یک تاریخ مشخص
    target_date = input(
        "\nتاریخ مورد نظر را وارد کنید (مثال: 2026-11-9): "
    ).strip()
    counts = count_logs_by_type_on_date(records, target_date)
    print(f"\n📊 تعداد لاگ‌ها در تاریخ {target_date}:")
    for log_type, count in counts.items():
        print(f"   {log_type}: {count}")
    if sum(counts.values()) == 0:
        print("   (هیچ لاگی برای این تاریخ یافت نشد)")

    # 3) روزی که بیشترین خطا را داشته
    day, count = day_with_most_errors(records)
    if day is None:
        print("\n⚠️ هیچ لاگ خطایی در فایل وجود ندارد.")
    else:
        print(f"\n🔥 بیشترین خطا در تاریخ {day} با {count} خطا ثبت شده است.")


if __name__ == "__main__":
    main()