# 同じ警告スコアの案件を業務の優先度と待ち時間で並べる

[教材の説明と前提条件](https://seino-prince.com/book/wormgpt-era-cybersecurity-visualizing-ai-scaled-attacks-designing-resilient-defenses-and-developing-real-world-security-tools/chapter/2bdb4ab5-d136-813b-9c6a-f058118123ca/section/2bdb4ab5-d136-8122-be28-dd34dfedc3af)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~python
# Fictional cases with an agreed business priority and minutes waiting.
cases = [("training", 2, 40), ("payroll", 1, 5), ("invoices", 1, 20)]
queue = sorted((priority, -wait, name) for name, priority, wait in cases)
order = [name for _, _, name in queue]
assert order == ["invoices", "payroll", "training"]
print(order)
~~~~
