# Satellite alarm context | 衛星の警報と指令履歴

A reproducible Python teaching example inspired by satellite telemetry research.
All events, thresholds and counts below are synthetic.

## ヒーターを入れた直後に、温度の警報が出たら？

10秒にヒーターを入れ、12秒に温度、13秒に電圧の警報が出たとします。
時刻だけを見れば、どちらも指令の直後です。この演習では、ヒーターの指令に対応する計測項目を温度だけと仮定します。

| 時刻 | 計測項目 | 判定の根拠 |
|---:|---|---|
| 12 s | 温度 | 指令から2秒。関連候補として記録 |
| 13 s | 電圧 | 時刻は近いが、対応する計測項目に含まれないため要確認 |
| 94 s | 温度 | 90秒の指令から4秒。判定区間の上限を含む |
| 95 s | 温度 | 同じ指令から5秒。区間外のため要確認 |

すべての警報を残し、直前の関連指令からの経過時間を表示します。
関連候補にも異常が含まれる可能性があります。要確認の警報も異常と確定したわけではありません。

## 実行方法

Python 3.9+ · standard library only

~~~sh
python demo.py
python -m unittest -v
~~~

## 時刻をずらして比べる

警報を固定し、指令だけを15秒遅らせます。架空の警報6件のうち、関連候補は3件から0件に変わります。
一度の時刻シフトだけでは、因果関係や統計的な有意性は判断できません。

**演習問題**　判定区間を4秒から5秒に広げると、どの警報の判定が変わりますか？
demo.py の window を変えて、予想と出力を比べてください。

This repository illustrates one idea using invented data. It contains no mission logs,
unpublished measurements or performance estimates. The example starts with existing
alarms and adds context. It does not predict faults or establish their causes.
