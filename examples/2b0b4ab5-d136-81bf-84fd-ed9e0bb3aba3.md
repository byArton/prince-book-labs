# Pythonのforとwhileを名札の印刷と紙送りで使い分ける

[教材の説明と前提条件](https://seino-prince.com/book/your-first-steps-in-python-beginner-intermediate-guide/chapter/2b0b4ab5-d136-816b-b008-d88bc87f3d50/section/2b0b4ab5-d136-81bf-84fd-ed9e0bb3aba3)

本文に登場するコードの抜粋です。設定例や疑似コード、ほかのファイルを前提にした断片も含みます。操作対象を確認し、練習環境で必要な部分だけを試してください。

~~~~python
names = ["Aya", "Lee", "Sol"]
for name in names:
    print("Badge", name)

offset = 3
while offset > 0:
    print("Advance", offset)
    offset -= 1
~~~~
