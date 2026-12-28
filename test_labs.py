"""21冊の考え方を架空の小さな入力で確かめる。接続先も個人情報も不要。"""
from collections import deque
from datetime import datetime, timedelta, timezone
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent


class Lessons(unittest.TestCase):
    def test_python(self) -> None:
        """修理代の例を実行し、無料の一台が台数だけを増やすか検査する。"""
        result = subprocess.check_output([sys.executable, str(ROOT / 'charges.py')], text=True)
        self.assertEqual(result.splitlines(), ['3', '55', '4', '55'])

    def test_flutter(self) -> None:
        """並べ替えを行い、位置でなく講座IDに選択を残す場合の期待値を確かめる。"""
        selected = {'b'}
        ids = ['a', 'b', 'c']
        ids.insert(0, 'new')
        self.assertEqual([key in selected for key in ids], [False, False, True, False])

    def test_next(self) -> None:
        """講座メニューの表示条件を、似たパスと直リンクで調べる。"""
        paths = ['/workshops', '/workshops/7', '/workshops-old', '/login']
        self.assertEqual([p.split('/')[1] == 'workshops' for p in paths],
                         [True, True, False, False])

    def test_supabase(self) -> None:
        """本人・同僚・部外者に見せたい件数を求める。実DBの権限検査は別途必要。"""
        rows = [('a', None), ('a', 'east')]
        readers = [('a', 'east'), ('b', 'east'), ('c', 'west'), ('guest', None)]
        counts = [sum(owner == user or (group is not None and group == team)
                      for owner, group in rows) for user, team in readers]
        self.assertEqual(counts, [2, 1, 0, 0])

    def test_vibe(self) -> None:
        """連続する二件の取消が一覧に残らないか確かめる。"""
        rows = [('A', False), ('B', True), ('C', True), ('D', False)]
        self.assertEqual([name for name, cancelled in rows if not cancelled], ['A', 'D'])

    def test_nginx(self) -> None:
        """架空のアクセス記録から集計対象によるヒット率の違いを確かめる。"""
        logs = ['HIT'] * 4 + ['MISS'] + ['BYPASS'] * 5
        eligible = [x for x in logs if x != 'BYPASS']
        self.assertEqual(eligible.count('HIT') / len(eligible), .8)
        self.assertEqual(logs.count('HIT') / len(logs), .4)

    def test_gas(self) -> None:
        """列の移動があっても見出しを頼りに同じ数量を読む。"""
        sheets = [(['品名', '数量'], ['茶', '2']),
                  (['品名', '棚', '単位', '数量'], ['茶', 'B', '箱', '2'])]
        for header, row in sheets:
            self.assertEqual(int(row[header.index('数量')]), 2)

    def test_three(self) -> None:
        """画素数と一画素4バイトから展開後の大きさを求める。追加領域を除く。"""
        self.assertEqual(4096 * 4096 * 4 // 2**20, 64)
        self.assertEqual(2048 * 2048 * 4 // 2**20, 16)

    def test_saas(self) -> None:
        """月末の総数と既存顧客の継続率を別々に計算する。"""
        before = set(range(100))
        after = set(range(10, 112))
        self.assertEqual(len(after), 102)
        self.assertEqual(len(before & after) / len(before), .9)

    def test_stripe(self) -> None:
        """SQLiteで途中中断、保存、同じ三席の再処理を順に検査する。"""
        result = subprocess.check_output([sys.executable, str(ROOT / 'tickets.py')], text=True)
        self.assertEqual(result.splitlines(), ['(0, 0)', '(3, 1)', '(3, 1)'])

    def test_git(self) -> None:
        """案内文の差分から、開場時刻だけを変えたか読み取る。"""
        from difflib import ndiff
        old = ['開場 10時', '開演 11時']
        new = ['開場 9時', '開演 11時']
        changed = [line for line in ndiff(old, new) if line.startswith(('+ ', '- '))]
        self.assertEqual(changed, ['- 開場 10時', '+ 開場 9時'])

    def test_electron(self) -> None:
        """ファイル選択の取消と内容が空のファイルを区別する。"""
        for value, expected in [(None, '書きかけ'), ('', ''), ('本文', '本文')]:
            self.assertEqual('書きかけ' if value is None else value, expected)

    def test_security(self) -> None:
        """十二行の架空の警告に関わる端末を重複なく数える。"""
        devices = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'b', 'b', 'd', 'd', 'g']
        self.assertEqual((len(devices), len(set(devices))), (12, 7))

    def test_response(self) -> None:
        """復旧連絡とテスト注文の片方だけで通常運用に戻らないか確認する。"""
        observations = [(False, False), (True, False), (False, True), (True, True)]
        self.assertEqual([notice and order for notice, order in observations],
                         [False, False, False, True])

    def test_continuity(self) -> None:
        """東京の9時5分とUTCの0時6分を同じ基準で比較する。"""
        japan = datetime(2026, 1, 8, 9, 5, tzinfo=timezone(timedelta(hours=9)))
        utc = datetime(2026, 1, 8, 0, 6, tzinfo=timezone.utc)
        self.assertEqual(utc - japan, timedelta(minutes=1))

    def test_algorithm(self) -> None:
        """時刻表で同時刻を含め、最終便後は候補が空になるか確認する。"""
        times = [485, 495, 520]
        self.assertEqual([next((t for t in times if t >= now), None)
                          for now in (495, 496, 521)], [495, 520, None])

    def test_graph(self) -> None:
        """一歩の重みが等しい地図で、循環と行き止まりを含む距離を確かめる。"""
        graph = {'入口': ['左', '右'], '左': ['入口', '右'], '右': ['出口'], '出口': []}
        distance = {'入口': 0}
        queue = deque(['入口'])
        while queue:
            room = queue.popleft()
            for neighbor in graph[room]:
                if neighbor not in distance:
                    distance[neighbor] = distance[room] + 1
                    queue.append(neighbor)
        self.assertEqual(distance, {'入口': 0, '左': 1, '右': 1, '出口': 2})

    def test_chatgpt(self) -> None:
        """回答数とラベルの総数を混同していないか検査する。"""
        tags = [['文面', '日程'], ['日程'], []]
        self.assertEqual((len(tags), sum(map(len, tags)), tags.count([])), (3, 3, 1))
        self.assertEqual(sum(bool(row) for row in tags), 2)

    def test_community(self) -> None:
        """同じ16人でも、母数を変えると比率が変わることを確かめる。"""
        registered, posted, replied = 50, 20, 16
        self.assertEqual((replied / registered, replied / posted), (.32, .8))

    def test_ai_safety(self) -> None:
        """二件ずつの警告と事実を照らし、未検知と誤警告を分ける。"""
        alerts, actual = {'a', 'b'}, {'b', 'c'}
        self.assertEqual((actual - alerts, alerts - actual), ({'c'}, {'a'}))

    def test_studio(self) -> None:
        """架空の受付番号で、再送と先頭の0を区別する。"""
        ids = ['001', '1', '001', 'W17', 'W170']
        self.assertEqual(list(dict.fromkeys(ids)), ['001', '1', 'W17', 'W170'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
