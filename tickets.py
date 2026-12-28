"""python3 tickets.py で架空の注文を再処理する。外部通信や実際の決済は行わない。"""
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE ticket (order_id TEXT NOT NULL, seat TEXT NOT NULL,
                     PRIMARY KEY (order_id, seat));
CREATE TABLE outbox (order_id TEXT PRIMARY KEY NOT NULL);
""")


def issue(order: str, seats: tuple[str, ...], interrupt: bool = False) -> None:
    """確定済みの注文と席を受け取り、一注文分の発券とメール予約を一緒に保存する。"""
    with db:
        for seat in seats:
            db.execute("INSERT INTO ticket VALUES (?, ?) ON CONFLICT(order_id, seat) DO NOTHING",
                       (order, seat))
            if interrupt:
                raise InterruptedError("保存途中に中断")
        db.execute("INSERT INTO outbox VALUES (?) ON CONFLICT(order_id) DO NOTHING", (order,))


def check(expected: tuple[int, int]) -> None:
    """期待する発券数と送信待ち件数を実測値と比べ、違えば例外を返す。"""
    actual = db.execute("SELECT (SELECT count(*) FROM ticket), (SELECT count(*) FROM outbox)").fetchone()
    if actual != expected:
        raise AssertionError((expected, actual))
    print(actual)


group = ("A1", "A2", "A3")
try:
    issue("order-1", group, interrupt=True)
except InterruptedError:
    check((0, 0))
issue("order-1", group)
check((3, 1))
# 完了通知が消えて、同じ注文を再処理する場合
issue("order-1", group)
check((3, 1))
db.close()
