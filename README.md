# Prince Book Labs

[The Prince Academy の技術教材](https://seino-prince.com/book)を読みながら、手元で小さな実験をするためのリポジトリです。最初は Python だけで試せます。

## まず一問だけ

チケットを三枚保存してから、同じ注文がもう一度届きました。送信を待っているメールは何通あるでしょうか。ダウンロードしたフォルダーで次のコマンドを実行してください。

```sh
python3 tickets.py
```

Windows で Python ランチャーを使う場合は `python3` を `py -3` に読み替えます。表示される数は発券とメール予約の順です。途中で取り消したときは `(0, 0)`、最後まで保存すると `(3, 1)`、再処理でも `(3, 1)`。メモリー上の SQLite のみを使います。実決済、並列更新、実際のメール配送は扱いません。

## 全21冊の練習問題

```sh
python3 -B -m unittest -v test_labs
```

Python 3.11 以降を想定しています。追加のパッケージ、APIキー、外部通信は不要です。掲載した入力例と期待結果を比べます。外部サービスの権限や端末の動作などは、各教材に記した環境でも確認してください。各行の「テスト」を開くと、該当する例を読めます。

| 教材 | 試すこと | コード |
|---|---|---|
| [Python入門｜変数から関数まで](https://seino-prince.com/book/your-first-steps-in-python-beginner-intermediate-guide) | 修理代の例を実行し、無料の一台が台数だけを増やすか検査する。 | [テスト](test_labs.py#L13) |
| [Flutter入門｜画面づくりとアニメーション](https://seino-prince.com/book/flutter-fundamentals-beautiful-app-development) | 並べ替えを行い、位置でなく講座IDに選択を残す場合の期待値を確かめる。 | [テスト](test_labs.py#L18) |
| [Next.jsのPages Router入門と保守](https://seino-prince.com/book/nextjs-practical-introduction-developers) | 講座メニューの表示条件を、似たパスと直リンクで調べる。 | [テスト](test_labs.py#L25) |
| [Supabase入門｜認証とデータベース](https://seino-prince.com/book/supabase-made-easy-first-steps-open-source-firebase-alternative) | 本人・同僚・部外者に見せたい件数を求める。実DBの権限検査は別途必要。 | [テスト](test_labs.py#L31) |
| [AIと進めるプログラミング入門](https://seino-prince.com/book/introduction-to-vibe-coding-mastering-intuitive-programming) | 連続する二件の取消が一覧に残らないか確かめる。 | [テスト](test_labs.py#L39) |
| [Nginx入門｜Webサーバーの設定とログ調査](https://seino-prince.com/book/mastering-nginx-beginners-guide-web-servers) | 架空のアクセス記録から集計対象によるヒット率の違いを確かめる。 | [テスト](test_labs.py#L44) |
| [Google Apps Scriptで日々の作業を減らす](https://seino-prince.com/book/introduction-to-google-apps-script-automate-workflows-boost-productivity) | 列の移動があっても見出しを頼りに同じ数量を読む。 | [テスト](test_labs.py#L51) |
| [Three.js入門｜ブラウザーで描く3D](https://seino-prince.com/book/threejs-for-creators-beginners-guide-3d-web) | 画素数と一画素4バイトから展開後の大きさを求める。追加領域を除く。 | [テスト](test_labs.py#L58) |
| [SaaSの立ち上げと事業検証](https://seino-prince.com/book/saas-startup-success-blueprint) | 月末の総数と既存顧客の継続率を別々に計算する。 | [テスト](test_labs.py#L63) |
| [Next.jsとStripeで作る決済と定期課金](https://seino-prince.com/book/stripe-nextjs-developer-guide-payments) | SQLiteで途中中断、保存、同じ三席の再処理を順に検査する。 | [テスト](test_labs.py#L70) |
| [GitHub入門｜変更を記録して共有する](https://seino-prince.com/book/getting-started-with-github-beginners-guide-version-control-collaboration) | 案内文の差分から、開場時刻だけを変えたか読み取る。 | [テスト](test_labs.py#L75) |
| [Electronで作るデスクトップアプリ](https://seino-prince.com/book/getting-started-with-electron-building-desktop-apps-for-web-developers) | ファイル選択の取消と内容が空のファイルを区別する。 | [テスト](test_labs.py#L83) |
| [情報セキュリティの基本](https://seino-prince.com/book/cyber-security-roadmap-beginners-2025-foundational-skills) | 十二行の架空の警告に関わる端末を重複なく数える。 | [テスト](test_labs.py#L88) |
| [セキュリティ実務｜監視と初動対応](https://seino-prince.com/book/cybersecurity-odyssey-navigating-2025s-defense-and-offense-with-applied-mastery-including-incident-response) | 復旧連絡とテスト注文の片方だけで通常運用に戻らないか確認する。 | [テスト](test_labs.py#L93) |
| [セキュリティ設計と事業継続](https://seino-prince.com/book/cyber-security-compass-2025-navigating-architecture-embracing-zero-trust-and-securing-your-cloud-frontier) | 東京の9時5分とUTCの0時6分を同じ基準で比較する。 | [テスト](test_labs.py#L99) |
| [アルゴリズム入門｜データ構造と計算量](https://seino-prince.com/book/unlocking-the-logic-your-first-steps-into-computer-algorithms) | 時刻表で同時刻を含め、最終便後は候補が空になるか確認する。 | [テスト](test_labs.py#L105) |
| [アルゴリズム応用編｜探索と計算量](https://seino-prince.com/book/unlocking-algorithmic-mazes-a-gentle-voyage-into-advanced-computer-science) | 一歩の重みが等しい地図で、循環と行き止まりを含む距離を確かめる。 | [テスト](test_labs.py#L111) |
| [ChatGPTへの頼み方と回答の確かめ方](https://seino-prince.com/book/it-finally-clicked-getting-good-at-chatgpt-when-theory-isnt-enough) | 回答数とラベルの総数を混同していないか検査する。 | [テスト](test_labs.py#L124) |
| [コミュニティ運営の設計と改善](https://seino-prince.com/book/community-strategy-2025-a-research-based-compendium-of-successful-brand-communities-and-business-playbooks) | 同じ16人でも、母数を変えると比率が変わることを確かめる。 | [テスト](test_labs.py#L130) |
| [生成AI時代の情報セキュリティと防御](https://seino-prince.com/book/wormgpt-era-cybersecurity-visualizing-ai-scaled-attacks-designing-resilient-defenses-and-developing-real-world-security-tools) | 二件ずつの警告と事実を照らし、未検知と誤警告を分ける。 | [テスト](test_labs.py#L135) |
| [Google Workspace Studioで始める業務自動化](https://seino-prince.com/book/first-steps-with-google-workspace-studio-ai-workflow-development-course-connecting-gmail-calendar-and-spreadsheets) | 架空の受付番号で、再送と先頭の0を区別する。 | [テスト](test_labs.py#L140) |

## 個別に動かせる例

| ファイル | 実行方法 | 確かめる結果 |
|---|---|---|
| [charges.py](charges.py) | `python3 charges.py` | 台数が3から4に増えても合計は55 |
| [temperature.js](temperature.js) | `node temperature.js` | 負の値の最大値、0、記録なしを区別し、順に -3、0、null |
| [tickets.py](tickets.py) | `python3 tickets.py` | 途中中断、確定、再処理の三通り |
| [curve_test.dart](test/curve_test.dart) | `flutter pub get` の後に `flutter test test/curve_test.dart` | 途中の移動量が直線で30、加速で30未満、減速で30より大きい |

## 記事別の抜粋

[コード索引](INDEX.md)は545記事の計596ブロックです。各記事の前提に依存する抜粋、設定例や疑似コードも含みます。テストの一括実行でこのフォルダーのコードが動くことはありません。シェルやSQLは処理対象を読み、練習環境で必要な箇所だけを使ってください。

2026年12月28日の確認環境は Python 3.15.2、Node.js 24.24.0、Flutter 3.50.3 です。
