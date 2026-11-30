from collections import defaultdict, Counter
from datetime import datetime


class LoginAnalyzer:
    def __init__(self):
        # دیکشنری: username -> لیست زمان‌های لاگین
        self.logs = defaultdict(list)

    def add_login(self, username, login_time_str):
        """ورودی زمان به صورت رشته 'YYYY-MM-DD HH:MM:SS'"""
        t = datetime.strptime(login_time_str, "%Y-%m-%d %H:%M:%S")
        self.logs[username].append(t)
        self.logs[username].sort()

    # ۱) هر کاربر در روز چند بار لاگین کرده؟
    def logins_per_user_per_day(self):
        result = defaultdict(Counter)  # username -> {date: count}
        for user, times in self.logs.items():
            for t in times:
                result[user][t.date()] += 1
        return result

    # ۲) هر روز چند کاربر منحصربه‌فرد لاگین کرده؟ + لیست آن‌ها
    def unique_users_per_day(self):
        day_to_users = defaultdict(set)
        for user, times in self.logs.items():
            for t in times:
                day_to_users[t.date()].add(user)
        return {d: sorted(u) for d, u in day_to_users.items()}

    # ۳) کاربرانی که فقط یک‌بار لاگین کرده‌اند
    def users_with_single_login(self):
        return [user for user, times in self.logs.items() if len(times) == 1]

    # ۴) کاربران با بیش از ۳ بار لاگین + فاصله زمانی بین لاگین‌ها
    def users_with_more_than_three(self):
        result = {}
        for user, times in self.logs.items():
            if len(times) > 3:
                gaps = [
                    (times[i] - times[i - 1]).total_seconds()
                    for i in range(1, len(times))
                ]
                result[user] = gaps
        return result


def main():
    analyzer = LoginAnalyzer()

    # داده نمونه
    data = [
        ("ali",     "2025-01-01 08:00:00"),
        ("ali",     "2025-01-01 12:30:00"),
        ("ali",     "2025-01-01 18:00:00"),
        ("ali",     "2025-01-02 09:00:00"),
        ("sara",    "2025-01-01 10:00:00"),
        ("sara",    "2025-01-01 15:00:00"),
        ("sara",    "2025-01-02 11:00:00"),
        ("sara",    "2025-01-02 16:00:00"),
        ("sara",    "2025-01-03 09:00:00"),
        ("reza",    "2025-01-01 09:00:00"),
        ("reza",    "2025-01-01 14:00:00"),
        ("reza",    "2025-01-02 10:00:00"),
        ("reza",    "2025-01-02 20:00:00"),
        ("maryam",  "2025-01-02 08:00:00"),
        ("hassan",  "2025-01-01 22:00:00"),
    ]

    for user, t in data:
        analyzer.add_login(user, t)

    # ۱) تعداد لاگین هر کاربر در هر روز
    print("=== تعداد لاگین هر کاربر در هر روز ===")
    for user, per_day in analyzer.logins_per_user_per_day().items():
        for day, count in per_day.items():
            print(f"{user} در {day}: {count} بار")

    # ۲) کاربران منحصربه‌فرد هر روز
    print("\n=== کاربران منحصربه‌فرد در هر روز ===")
    for day, users in sorted(analyzer.unique_users_per_day().items()):
        print(f"{day}: {len(users)} کاربر -> {users}")

    # ۳) کاربران تک‌لاگین
    print("\n=== کاربران با فقط یک لاگین ===")
    print(analyzer.users_with_single_login())

    # ۴) کاربران با بیش از ۳ لاگین و فاصله زمانی بین‌شان
    print("\n=== کاربران با بیش از ۳ لاگین و فاصله‌ها (ثانیه) ===")
    for user, gaps in analyzer.users_with_more_than_three().items():
        print(f"{user}: {gaps}")


if __name__ == "__main__":
    main()