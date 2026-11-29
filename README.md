# 生活保護のしらべもの

YouTubeチャンネル「リベル_Liber」の生活保護配信で使う、解説ページと調べものツールを集めたところ。

**公開URL: https://ailiber1.github.io/seikatsuhogo/**

生活保護に関して作ったものは、資料もツールも元データも生成スクリプトも、すべてこのリポジトリで管理する。
バラバラに散らさない。ローカルのフォルダには残さない。

---

## 中身

| ファイル | 種類 | 内容 | 公開URL |
|---|---|---|---|
| `index.html` | 一覧 | 視聴者に伝える1つのリンク。カードの格子・種類タブ・検索つき | [/](https://ailiber1.github.io/seikatsuhogo/) |
| `hub-items.js` | 一覧 | 一覧に並ぶカードのデータ。足すときはここに1行 | — |
| `related.js` | 部品 | ページの下に「あわせて読みたい」を出し、鍵付きページへの本文リンクを押せなくする。ページごとの関連は中の `RELATED` に書く。まとめサイト以外の全ページが読み込む（`count_snippet.py` が自動で入れる） | — |
| `video-embed.js` | 部品 | YouTube動画を「押したら読み込む」形で置く。全ページ共通 | — |
| `sodan.html` | ツール | 生活の相談窓口をさがす（全国1,370か所） | [/sodan.html](https://ailiber1.github.io/seikatsuhogo/sodan.html) |
| `tokurei.html` | ツール | 特例加算しらべ（自分がいくら増えるか） | [/tokurei.html](https://ailiber1.github.io/seikatsuhogo/tokurei.html) |
| `fuyo.html` | 解説 | 生活保護を申請すると家族に通知は行くのか（扶養照会） | [/fuyo.html](https://ailiber1.github.io/seikatsuhogo/fuyo.html) |
| `basic-income.html` | 解説 | ベーシックインカムは、世界でどうなっているのか（世界の実験・制度化・日本・AIとの関係） | [/basic-income.html](https://ailiber1.github.io/seikatsuhogo/basic-income.html) |
| `tsuika.html` | ツール | 追加給付しらべ（最高裁判決の追加給付で、対象か・申し出が必要か・申し出先） | [/tsuika.html](https://ailiber1.github.io/seikatsuhogo/tsuika.html) |
| `tsuika-setsumei.html` | 解説 | 保護費の追加給付、期限までに申し出ないと0円（最高裁判決・金額の例・申し出のしかた） | [/tsuika-setsumei.html](https://ailiber1.github.io/seikatsuhogo/tsuika-setsumei.html) |
| `tokurei-setsumei.html` | 解説 | 生活保護費が10月から上がる。上がらない人もいる理由 | [/tokurei-setsumei.html](https://ailiber1.github.io/seikatsuhogo/tokurei-setsumei.html) |
| `hogohi.html` | ツール | 保護費しらべ（市区町村・人数・年齢から、保護費が毎月いくらか。生活扶助＋住宅扶助の上限） | [/hogohi.html](https://ailiber1.github.io/seikatsuhogo/hogohi.html) |
| `kyuryo.html` | ツール | 給料いくら残るしらべ（働いた給料・臨時収入のうち、手元に残る額と保護費から差し引かれる額） | [/kyuryo.html](https://ailiber1.github.io/seikatsuhogo/kyuryo.html) |
| `hima.html` | ツール | 暇人スキャン（ふだんの1日を国の平均・リスナーの平均とくらべて、暇人かどうか判定）。**リスナーの結果を名前なしで保存する唯一のツール**（下の「リスナーの結果の保存」） | [/hima.html](https://ailiber1.github.io/seikatsuhogo/hima.html) |
| `hima-setsumei.html` | 解説 | 生活保護は暇じゃない。3年目の1日を国の平均とくらべた（国の定義だと収入のある仕事は7時間30分で「かなりの暇人」、ながらAI作業まで足すと作業時間は合計16時間45分） | [/hima-setsumei.html](https://ailiber1.github.io/seikatsuhogo/hima-setsumei.html) |
| `anti.html` | 解説 | アンチコメ図鑑。このチャンネルの動画185本のコメント880件を全部読み、アンチコメ151件を11種類に分けて多い順に並べた。原文（投稿者名なし）、法律と国の資料での答え、ほかの生活保護YouTuber 11チャンネルとの比較（名前は伏せる） | [/anti.html](https://ailiber1.github.io/seikatsuhogo/anti.html) |
| `anti-kaeshi.html` | ツール | アンチコメ返し（言われた言葉を選ぶと、同じ種類が何件届いたかと、事実での答え・原文の引用が出る） | [/anti-kaeshi.html](https://ailiber1.github.io/seikatsuhogo/anti-kaeshi.html) |
| `chokin.html` | ツール | 貯金の境目しらべ（申請のとき手元に残せるお金＝最低生活費の5割の目安、車・家電・保険など持ち物ごとに売る必要があるか） | [/chokin.html](https://ailiber1.github.io/seikatsuhogo/chokin.html) |
| `chokin-setsumei.html` | 解説 | 生活保護を受けられる貯金の境目は、いくら？（3年目の申請の実体験・課長通知の「5割」・家具家電は売らなくていい） | [/chokin-setsumei.html](https://ailiber1.github.io/seikatsuhogo/chokin-setsumei.html) |
| `blacklist.html` | ツール | ブラックリスト、いつ消える？しらべ（破産手続開始決定と免責確定の年月から、CIC・JICC・全国銀行個人信用情報センターで記録がいつまで残るかの目安） | [/blacklist.html](https://ailiber1.github.io/seikatsuhogo/blacklist.html) |
| `jikohasan-setsumei.html` | 解説 | 【借金に悩む人へ】自己破産は人生の終わりじゃなかった（私の申請〜終了の記録と当時の動画6本・裁判所の説明・「ブラックリスト」は5〜7年・クレジットとデビットカード・法テラス） | [/jikohasan-setsumei.html](https://ailiber1.github.io/seikatsuhogo/jikohasan-setsumei.html) |
| `shitsugyo.html` | ツール | 失業・低収入チェック（仕事を失った人は失業給付の日数・1日の額・待つ期間とその後の支え、働いている人は生活保護の基準より何円少ないか） | [/shitsugyo.html](https://ailiber1.github.io/seikatsuhogo/shitsugyo.html) |
| `shitsugyo-setsumei.html` | 解説 | 失業者180万人、次はあなたかも。仕事を失っても、生活保護を頼っていい理由（クビにならないは本当？・3段の支え・私がこぼれた話・働いていても受けられる・年収250万円との比べ） | [/shitsugyo-setsumei.html](https://ailiber1.github.io/seikatsuhogo/shitsugyo-setsumei.html) |
| `tamerai.html` | ツール | ためらう理由チェック（使っていない・迷っている理由を選ぶと、それが本当に壁なのかを国の文書の原文で確かめられる。場所・人数・年齢・収入・手元のお金から、生活保護の線より下かどうかも計算） | [/tamerai.html](https://ailiber1.github.io/seikatsuhogo/tamerai.html) |
| `hosoku-setsumei.html` | 解説 | 生活保護を使えている人は、2割だけ？（国が国会で答えた22.6%・43.7%、数字が古いこと、申請した人の多くは通っていること、使わない5つの理由と国の文書の答え） | [/hosoku-setsumei.html](https://ailiber1.github.io/seikatsuhogo/hosoku-setsumei.html) |
| `naiwake-quiz.html` | ツール | 生活保護イメージ当てクイズ（受けているのはどんな人か、5問に予想で答えて国の調査の数字と答え合わせ。高齢者世帯・20代30代・ひとり暮らし・その他の世帯で働いている割合・5年以上） | [/naiwake-quiz.html](https://ailiber1.github.io/seikatsuhogo/naiwake-quiz.html) |
| `naiwake-setsumei.html` | 解説 | 生活保護は、怠け者ばかり？（受けている世帯の内訳55.2%・25.6%・3.4%・15.8%、押すと色がつく100世帯の図、年齢、ひとり暮らし84.7%・平均9年6か月、受け始めた理由） | [/naiwake-setsumei.html](https://ailiber1.github.io/seikatsuhogo/naiwake-setsumei.html) |
| `ai-shitsugyo-setsumei.html` | 解説 | コンサル倒産が過去最多！AI失業は、日本でも？（経営コンサルの倒産167件・2026年1〜5月74件、生成AIを活用する会社の16.1%が人員抑制の可能性、アメリカの解雇理由1位はAI 12万136人、22〜25歳19%、2040年に事務職約437万人余る推計） | [/ai-shitsugyo-setsumei.html](https://ailiber1.github.io/seikatsuhogo/ai-shitsugyo-setsumei.html) |
| `nokoseru-setsumei.html` | 解説 | 生活保護でも、労働収入の一部は引かれずに貯められる（基礎控除・就労自立給付金・自立更生。配信者がケースワーカーに言われたことは体験として分けて記載） | [/nokoseru-setsumei.html](https://ailiber1.github.io/seikatsuhogo/nokoseru-setsumei.html) |
| `nokoseru.html` | ツール | 生活保護で働いたら、いくら残せる？（給料と世帯から、毎月引かれない額・半年の合計・就労自立給付金の見込み） | [/nokoseru.html](https://ailiber1.github.io/seikatsuhogo/nokoseru.html) |
| `hoken-setsumei.html` | 解説 | 失業保険をもらえるのは、4人に1人だけ？（2024年度 失業者175万人・受給者42.7万人＝24.4%の試算、もらえない4つの理由：新たに求職50万人・週20時間未満・1年以上の失業58万人・病気） | [/hoken-setsumei.html](https://ailiber1.github.io/seikatsuhogo/hoken-setsumei.html) |
| `motsu.html` | ツール | 失業したら、お金は何か月もつ？（貯金・生活費・失業保険から貯金が尽きる月を試算し、失業期間別の割合と比べる） | [/motsu.html](https://ailiber1.github.io/seikatsuhogo/motsu.html) |
| `ai2040.html` | ツール | 2040年しごとしらべ（仕事の種類・業界・学歴・都道府県から、経産省の推計で2040年に余る側か足りない側か） | [/ai2040.html](https://ailiber1.github.io/seikatsuhogo/ai2040.html) |
| `chiiki.html` | ツール | 住む場所の暮らしやすさしらべ（市区町村を選ぶと、生活扶助・冬季加算・家賃の上限と、物価・ごみ袋・52都市の順位。物差しを選んで52都市を並べかえられる） | [/chiiki.html](https://ailiber1.github.io/seikatsuhogo/chiiki.html) |
| `chiiki-setsumei.html` | 解説 | 同じ生活保護でも、住む場所でこんなに違う（北見市のごみ袋10枚1,350円（1枚135円）から。物価・光熱費−冬季加算・車なしの暮らしにくさ・ごみ袋・家賃の上限・水道代の6つの物差しで52都市を比べたランキング） | [/chiiki-setsumei.html](https://ailiber1.github.io/seikatsuhogo/chiiki-setsumei.html) |
| `nukedasenai-setsumei.html` | 解説 | 生活保護から抜け出せない理由5つ（やめた世帯の49.5%は死亡・働いてやめたのは15.1%・病気が治ってやめたのは0.4%、年齢別の働いてやめた割合、基礎控除、抜けた後の国保・年金、また受け始めた42,958世帯・1年以内44.8%、3年目の本音） | [/nukedasenai-setsumei.html](https://ailiber1.github.io/seikatsuhogo/nukedasenai-setsumei.html) |
| `nukedasenai.html` | ツール | 抜け出せない理由アンケート（受けている／受けていた／受けていないと、いちばんの理由を選ぶと、答えた人の割合がリアルタイムで出る）。**リスナーの答えを名前なしで保存する2つ目のツール**（下の「リスナーの結果の保存」） | [/nukedasenai.html](https://ailiber1.github.io/seikatsuhogo/nukedasenai.html) |
| `houritsu-setsumei.html` | 解説 | 【窓口では教えてくれない】生活保護で知っておくと役立つ法律5つ（申請は止められない・結果は書面で理由つき14日以内と審査請求・不利益変更の禁止・差押えと公課の禁止・指導の自由の尊重と従う義務。引用は原文のまま、「言いすぎないでおきます」の注記つき） | [/houritsu-setsumei.html](https://ailiber1.github.io/seikatsuhogo/houritsu-setsumei.html) |
| `houritsu.html` | ツール | こんなとき、法律では？しらべ（「家族に相談してから」「書類がそろってから」「結果に納得できない」「保護費が減らされた」など11の場面を選ぶと、生活保護法・通知の原文が出る） | [/houritsu.html](https://ailiber1.github.io/seikatsuhogo/houritsu.html) |
| `hikkoshi-setsumei.html` | 解説 | 生活保護でも引っ越し費用は出る？出る条件と出ない条件（出るのは課長通知 問（第7の30）の18の場合だけ・敷金等は特別基準額×3・引っ越し代は事前承認の実費・敷金の返還は収入・配信者の初期費用0円物件の内見の体験。`scripts/gen_hikkoshi.py` が生成） | [/hikkoshi-setsumei.html](https://ailiber1.github.io/seikatsuhogo/hikkoshi-setsumei.html) |
| `hikkoshi.html` | ツール | 引っ越し費用 出る？しらべ（理由・引っ越し先・人数を選ぶと、18の場合の何番に当たるか・敷金等の上限・家賃の上限・やる順番が原文つきで出る。`scripts/gen_hikkoshi.py` が生成） | [/hikkoshi.html](https://ailiber1.github.io/seikatsuhogo/hikkoshi.html) |
| `kagu-setsumei.html` | 解説 | 生活保護で、ストーブを買うお金は出る？布団や家具が出る条件（局長通知 第7の2の(5)(6)：5つの場面・初めての冬の暖房器具31,000円/FF式等78,000円・エアコン（問 第7の99）・布団の再生15,300円/新規22,500円・家具36,700円・現物給付が原則・受給中に壊れたら（問 第8の61の貸付の扱い）。`scripts/gen_kagu.py` が生成、`scripts/verify_kagu.py` で照合） | [/kagu-setsumei.html](https://ailiber1.github.io/seikatsuhogo/kagu-setsumei.html) |
| `kagu.html` | ツール | ストーブ・布団・家具 出る？しらべ（ほしい物・場面・事情を選ぶと、出るか・上限・原文・次にやること。`scripts/gen_kagu.py` が生成） | [/kagu.html](https://ailiber1.github.io/seikatsuhogo/kagu.html) |
| `mitoshi-setsumei.html` | 解説 | 生活保護費の見直しが本格化。国の検証で分かった数字（第64回基準部会 資料1：夫婦子1人の低所得世帯の生活扶助相当支出161,998円と基準額148,681円の差9.0%・食料の寄与・第1十分位の妥当性の論点・世帯構成別の中位所得対比・長崎市ひとりの「もしも」。`scripts/gen_mitoshi.py` が生成、`scripts/verify_mitoshi.py` で照合） | [/mitoshi-setsumei.html](https://ailiber1.github.io/seikatsuhogo/mitoshi-setsumei.html) |
| `mitoshi.html` | ツール | 見直しのもしもしらべ（市区町村・人数・年齢を選ぶと、今の生活扶助と、もし◯%変わったら月・年いくら変わるか、国の検証で近い世帯の結果。`scripts/gen_mitoshi.py` が生成） | [/mitoshi.html](https://ailiber1.github.io/seikatsuhogo/mitoshi.html) |
| `fuyu-setsumei.html` | 解説 | 冬の生活保護費はいくら増える？11月と12月の上乗せ（冬季加算と期末一時扶助・月ごとの棒・冬季加算の1.3倍・越年資金の扱い・12月の支出の増え方と第63回基準部会の見直し（Ⅵ区の1か月短縮の集計結果）。`scripts/gen_fuyu.py` が生成） | [/fuyu-setsumei.html](https://ailiber1.github.io/seikatsuhogo/fuyu-setsumei.html) |
| `fuyu.html` | ツール | 冬の上乗せしらべ（市区町村・人数を選ぶと、冬季加算の区と期間・月ごとの上乗せ・12月の期末一時扶助・冬の合計が出る。`scripts/gen_fuyu.py` が生成） | [/fuyu.html](https://ailiber1.github.io/seikatsuhogo/fuyu.html) |
| `teishi-setsumei.html` | 解説 | 生活保護は、働くといくらで止まる？（保護費＝最低生活費−認められる収入・止まる目安＝最低生活費＋基礎控除・ひとり暮らし20〜40歳で札幌市・長崎市・東京23区の例・停止と廃止の分かれ目はおおむね6か月・止まる前に確かめること。`scripts/gen_teishi.py` が生成） | [/teishi-setsumei.html](https://ailiber1.github.io/seikatsuhogo/teishi-setsumei.html) |
| `teishi.html` | ツール | 止まるラインしらべ（市区町村・人数・年齢を選ぶと、働いた給料が月いくらに届くと保護が必要なくなる目安かが出る。家賃・天引きの入力、今月の給料を入れた保護費と手元の合計。`scripts/gen_teishi.py` が生成） | [/teishi.html](https://ailiber1.github.io/seikatsuhogo/teishi.html) |
| `kuruma-setsumei.html` | 解説 | 生活保護でも、車は持てる？（原則は持てない・例外は通勤4つの場合／通院5つの条件／失業中の処分保留・壊れたときの買い替え4つの条件と事前の承認。引用は課長通知 問（第3の9）（第3の9の2）（第3の12）（第3の23）。`scripts/gen_kuruma.py` が生成） | [/kuruma-setsumei.html](https://ailiber1.github.io/seikatsuhogo/kuruma-setsumei.html) |
| `kuruma.html` | ツール | 車は持てる？しらべ（車の使い道と事情を選ぶと、条件の一覧が原文つきで出て、当てはまるものに印をつけて満たしているか確かめられる。`scripts/gen_kuruma.py` が生成） | [/kuruma.html](https://ailiber1.github.io/seikatsuhogo/kuruma.html) |
| `nenkin-setsumei.html` | 解説 | 年金を月7万円もらっても、生活保護に負ける？（老齢基礎年金の満額 月70,608円と40年納付・65〜69歳ひとりの生活扶助68,850〜76,880円でほぼ互角・差がつくのは家賃と医療費（本人負担なし）・年金は全額が収入として差し引かれ足りない分を受けられる。`scripts/gen_nenkin.py` が生成、`scripts/verify_nenkin.py` で照合） | [/nenkin-setsumei.html](https://ailiber1.github.io/seikatsuhogo/nenkin-setsumei.html) |
| `nenkin.html` | ツール | 年金と生活保護くらべ（市区町村・世帯・年齢と年金の月額を入れると、最低生活費とくらべた勝ち負けと、足りない分の月額。家賃は上限・実際の額・持ち家を選べる。`scripts/gen_nenkin.py` が生成） | [/nenkin.html](https://ailiber1.github.io/seikatsuhogo/nenkin.html) |
| `database.rules.json` / `firebase.json` / `.firebaserc` | 設定 | 暇人スキャンと抜け出せない理由アンケートの保存先（Firebase Realtime Database）の書き込みルール | — |
| `data/` | データ | ページに埋め込む元データ（JSON） | — |
| `scripts/` | スクリプト | 公的資料からデータを作り、ページを生成する | — |

## data/ の中身

| ファイル | 内容 | 出典 |
|---|---|---|
| `madoguchi.json` | 全国の自立相談支援機関 1,370か所（窓口名・住所・電話・メール） | 厚労省が案内する「令和7年度 自立相談支援機関窓口情報」 |
| `kyuchi_by_city.json` | 全1,741市区町村の級地区分 | 厚労省「お住まいの地域の級地を確認」＋総務省「全国地方公共団体コード」 |
| `keika.json` | 生活扶助本体に係る経過的加算（世帯人数×年齢×級地） | 厚労省「生活扶助基準額の算出方法（令和8年4月）」別表(1) |
| `ages.json` | 経過的加算の年齢区分 | 同上 |
| `jutaku_limit.json` | 住宅扶助（家賃）の上限。都道府県×1〜3級地と指定都市・中核市、1人〜7人以上。公式資料との照合結果も入れてある | 平成27年4月14日 社援発0414第9号の別表（写し `jutaku_limit_2015_source.pdf`）。厚労省・埼玉県・札幌市の公式の数字と照合 |
| `kiso_kojo.json` | 勤労収入の基礎控除額表（1人目・2人目以降）、新規就労控除・20歳未満控除・臨時収入の扱い | 厚労省「生活保護法による保護の実施要領について」（次官通知）別表（法令等データベースの画像から書き写し） |
| `jikan_r3.json` | 1日の生活時間の平均（曜日×男女×働いているか×5歳刻みの年齢）。20種類の行動を6項目にまとめたもの | 総務省「令和3年社会生活基本調査」第7-1表（写し `shakai2021_t7-1_source.xlsx`） |
| `anti.json` | アンチコメの本文と種類（投稿者名なし）、ほかのチャンネルの集計（チャンネル名なし・Aさん〜Kさん）。2026年10月1日に、公開コメントとAIモデレーターの記録を1件ずつ読んで分けたもの | このチャンネルと、ほかの生活保護系チャンネルのコメント欄 |
| `blacklist.json` | 3つの信用情報機関で、自己破産の記録をいつから何年持つかの決まり（原文・出典つき）と注意点 | 全国銀行個人信用情報センター「登録情報開示報告書の見方」Q5・Q6、CIC・JICCのFAQと登録期間のページ |
| `jikohasan.json` | 自己破産の解説で使った動画6本・引用した原文・出典URL・確認日、配信者本人が伝えた事実 | 千葉地裁・大分地裁（写し `jikohasan_chiba_source.pdf`・`jikohasan_oita_source.pdf`）、CIC・JICC・全国銀行個人信用情報センター、全国銀行協会、法テラス |
| `shitsugyo.json` | 失業給付（基本手当）の日数の表・受ける条件・給付制限・1日の額の計算式（令和8年8月1日から）、求職者支援制度・住居確保給付金・生活保護の原文、労働力調査・解雇・希望退職・倒産の数字 | ハローワーク（写し `hellowork_benefitdays_source.html`）、厚労省「基本手当日額の計算式及び金額」（写し `kihon_nichigaku_r8_source.pdf`）、総務省 労働力調査 2026年8月分（写し `rodo_2026_08_gaiyou_source.pdf`）、東京商工リサーチ、e-Gov |
| `hosoku.json` | 基準より収入が少ない世帯のうち生活保護を使っている割合（国の推計と国会答弁の原文）、被保護者調査 2026年7月分の件数、ためらう理由9つの答えと原文、配信者本人の体験 | 国会会議録（2018〜2025年）、厚労省「生活保護基準未満の低所得世帯数の推計について」（写し `teishotoku_suikei_h22_source.pdf`）、被保護者調査 令和8年7月分概数（写し `hihogosha_2026_07_source.pdf`）、厚労省「生活保護制度に関するＱ＆Ａ」（写し `seiho_qa_source.pdf`）、「生活保護を申請したい方へ」、次官通知 |
| `naiwake.json` | 受けている世帯・人の内訳（世帯の種類・働いているか・年齢・ひとり暮らし・受けている期間・受け始めた理由）の件数と割合、クイズ5問 | 厚労省 被保護者調査 令和8年7月分概数（写し `hihogosha_2026_07_source.pdf`）、令和6年度 年次調査（確定値）結果の概要（写し `hihogosha_nenji_r6_gaiyou_source.pdf`）、令和5年度 月次調査（確定値）結果の概要（写し `hihogosha_r5_kakutei_gaiyou_source.pdf`） |
| `nokoseru.json` | 臨時的収入の8,000円・収入として認定しないもの（自立更生）・自立更生の用途と計画・就労自立給付金の算定方法の原文と数字、配信者本人の話 | 次官通知・局長通知・課長通知の第8（写し `jikan_tsuchi_dai8_source.html`・`kyokucho_tsuchi_dai8_source.html`・`kacho_tsuchi_dai8_source.html`）、就労自立給付金の支給について（写し `shuro_jiritsu_kyufukin_source.html`） |
| `shitsugyo_hoken.json` | 失業保険の受給者数（年報）・完全失業者数と求職理由（労働力調査 年度平均）・失業期間別（詳細集計）・週10時間への拡大・受給の条件・待期・給付制限の原文と数字 | 雇用保険事業年報 令和6年度（写し `koyouhoken_nenpo_r06_source.pdf`）、労働力調査 2025年度平均（写し `rodo_nendo2025_gaiyou_source.pdf`）・詳細集計 2026年4～6月期（写し `rodo_shosai_2026q2_gaiyou_source.pdf`）、労働力調査 用語の解説（写し `rodo_definit_source.pdf`）、厚労省 令和6年雇用保険制度の改正（写し `koyouhoken_kaisei_r6_source.pdf`）、ハローワーク（写し `hellowork_basicbenefit_source.html`・`hellowork_procedure_source.html`・`hellowork_benefitdays_source.html`） |
| `ai_shitsugyo.json` | AIと失業の解説の数字と原文（コンサルの倒産・休廃業、生成AIと人員、アメリカの解雇理由、若い人の雇用、失業率）、経済産業省の2040年推計の表（職種・業界×職種・学歴×職種・地域）、配信者本人の発言 | 帝国データバンク（写し `tdb_consulting_2026_1-5_source.pdf`）、東京商工リサーチ（写し `tsr_ai_2026_04_source.html`）、Challenger, Gray & Christmas（写し `challenger_2026_09_source.pdf`）、スタンフォード大学（写し `stanford_canaries_2026_08_source.pdf`）、経済産業省「2040年の就業構造推計（改訂版）」（写し `meti_shugyo2040_kaitei_source.pdf`）、労働力調査（写し `rodo_2026_08_gaiyou_source.pdf`） |
| `houritsu.json` | 「こんなとき、法律では？しらべ」の11場面（答え・原文の引用・出典）と出典の一覧 | 下の2つと次の写し |
| `houritsu_law.json` | 生活保護法 第2・7・24・27・56・57・58・62・64・65・69条、行政不服審査法 第18・82条の原文（`scripts/extract_houritsu_law.py` がe-Govから取得） | e-Gov法令検索 |
| `hikkoshi.json` | 引っ越し費用が出る18の場合（課長通知 問（第7の30））と、局長通知・課長通知の引用の原文。配信者の言い換え（plain・group）つき | 下の写し |
| `jisshi_yoryo_r8_source.pdf` | 厚労省「2026（令和8）年4月1日施行 生活保護実施要領等」の写し（告示・次官通知・局長通知・課長通知・問答集。未定稿の注記あり） | https://www.mhlw.go.jp/content/001677054.pdf |
| `tokubetsu_kijun.json` | 住宅扶助の特別基準額（局長通知 第7の4の(1)のオ）。都道府県×級地と指定都市・中核市、1人〜7人以上。引っ越しの敷金等の上限はこの額×3 | `jutaku_limit_2015_source.pdf` の別表2 |
| `kagu.json` | 家具什器費・暖房器具・冷房器具・布団類の5つの場面・原文・上限額・災害の世帯人員別の額 | `jisshi_yoryo_r8_source.pdf`（実施要領 2026年4月施行） |
| `mitoshi.json` | 第64回基準部会 資料1の数字（夫婦子1人の基準額・生活扶助相当支出・差、食料、改善の指標、世帯構成別の中位所得対比） | `kijunbukai64_shiryo1_source.pdf`（第64回 資料1の写し） |
| `fuyu.json` | 冬季加算（Ⅰ〜Ⅵ区・1〜9人と10人以上の加算・期間）、期末一時扶助（級地×人数、改正前の額も）、地区の区分、基準部会の12月の支出の数字 | 下の告示の写し・実施要領・基準部会の資料 |
| `teishi_law.json` | 生活保護法 第8条（基準及び程度の原則）・第26条（保護の停止及び廃止）の原文（`scripts/extract_teishi_law.py` がe-Govから取得）。止まる目安の計算には、既存の `kijun_r8.json`・`keika.json`・`jutaku_limit.json`・`kiso_kojo.json`・`kyuchi_by_city.json` を使う | e-Gov法令検索。停止・廃止の分かれ目（おおむね6か月）は `jisshi_yoryo_r8_source.pdf` の課長通知 問（第10の12） |
| `kuruma.json` | 車の保有が認められる場合と条件（通勤4つの場合・通院2つの場合×5つの条件・失業中の処分保留・買い替え4つの条件）の原文の引用と、やさしい言い換え | `jisshi_yoryo_r8_source.pdf` の課長通知 第3 問（第3の9）（第3の9の2）（第3の12）（第3の23）、`seikatsuhogo_page_source.html`（厚労省「生活保護を申請したい方へ」） |
| `kokuji158_p4_source.html` / `kokuji158_p7_source.html` | 生活保護法による保護の基準（告示）の厚労省 法令等データベースのページ（4ページ＝冬季加算と期末一時扶助の表、7ページ＝地区の区分）。2026年11月8日取得 | https://www.mhlw.go.jp/web/t_doc?dataId=82051000&dataType=0&pageNo=4 |
| `kijunbukai63_shiryo1_source.pdf` / `kijunbukai63_shidai_source.pdf` | 第63回 社会保障審議会生活保護基準部会（2026年11月5日）資料1と議事次第 | https://www.mhlw.go.jp/stf/newpage_77177.html |
| `jikan_tsuchi_dai9_source.html` / `kacho_tsuchi_dai9_source.html` / `seikatsuhogo_page_source.html` | 次官通知 第9、課長通知 第9（問1〜問3）、厚労省「生活保護を申請したい方へ」の写し（2026年11月2日取得） | 厚労省 |
| `research_keywords.json` | 他のチャンネルの伸びているタイトルを調べるときの検索語と参考チャンネル（`/seiho-week` の下調べ用） | ユーザーが挙げた参考チャンネルと、2026年10月12日に使った検索語 |
| `nenkin.json` | 年金と生活保護のくらべの引用（年金の満額・40年納付・保護費＝最低生活費−収入・医療扶助の本人負担なし・年金は実際の受給額を認定）と例の地域 | 厚労省「令和8年度の年金額改定」（写し `nenkin_kaitei_r8_source.html`）、日本年金機構「年金給付～第一部～」令和8年度（写し `nenkin_kyufu2026_source.pdf`）、厚労省「生活保護制度」（写し `mhlw_seikatsuhogo_seido_source.html`）、次官通知 第8（写し `jikan_tsuchi_dai8_source.html`） |
| `kijun_r8.json` | 生活扶助の第1類・第2類・逓減率・特例加算と、照合用のモデル世帯9類型 | 厚労省「生活扶助基準額の算出方法（令和8年4月）」＋第55回生活保護基準部会 資料4 |
| `chiiki.json` | 地域で差が出る負担: 消費者物価地域差指数（都道府県・都市）、家計調査の電気・ガス・灯油・上下水道・ガソリン（52都市）、冬季加算の額と地区（告示）、全1,741市区町村の燃やすごみが有料か | 総務省「消費者物価地域差指数 2025年」（写し `chiikisa_2025_source.pdf`）、家計調査 品目別ランキング 2023〜2025年平均（写し `kakei_rank14_2023-2025_source.xlsx`）、保護の基準（昭和38年厚生省告示第158号・2026年10月1日適用）、環境省 一般廃棄物処理実態調査 令和5年度（66MBのため写しは置かず、URLは `scripts/extract_chiiki.py`） |
| `gomi_bag.json` | 燃やすごみが有料の22都市と北見市の、指定袋1枚の値段と、生活保護の世帯の減免（公式ページで確かめられたものだけ） | 各市の公式ページ（那覇市だけは民間サイト）、旭川市 資料3（写し `asahikawa_genmen_2025_source.pdf`） |
| `nukedasenai.json` | 保護をやめた理由（世帯類型別・世帯主の年齢別）、また受け始めた世帯（前にやめてからの期間×理由）、年間の保護開始世帯数と、解説で使った計算（`scripts/extract_nukedasenai.py` が作る） | 厚労省 被保護者調査 令和6年度 月次調査 確定値 第34表・第37表・第30表・第6表（写し `hihogosha_r6_t34_haishi_source.xlsx`・`hihogosha_r6_t37_haishi_age_source.xlsx`・`hihogosha_r6_t30_saijukyu_source.xlsx`・`hihogosha_n6_kaishi_source.xlsx`）、報道発表資料（写し `hihogosha_r6_kakutei_houdou_source.pdf`） |
| `chiiki_rank.json` | 52都市の6つの物差しの値・順位・総合順位（`scripts/rank_chiiki.py` が作る） | 上の2つと級地・基準額・住宅扶助の上限 |

## scripts/ の中身

| ファイル | 役割 |
|---|---|
| `fetch_madoguchi.py` | 相談窓口の一覧を取得して `data/madoguchi.json` を作る |
| `gen_madoguchi_tool.py` | `data/madoguchi.json` から `sodan.html` を生成する |
| `gen_tsuika_tool.py` | `data/kyuchi_by_city.json` を `tsuika.template.html` に埋め込んで `tsuika.html` を生成する |
| `report_counts.py` | GoatCounter から、ページごとの開かれた回数とツールごとの結果が出た回数を取り出す（鍵はキーチェーンから読む） |
| `count_snippet.py` | 利用回数の計測（GoatCounter・SRI付き）を全ページに入れる。生成スクリプトからも使う |
| `gen_kyuryo_tool.py` | `data/kiso_kojo.json` を `kyuryo.template.html` に埋め込んで `kyuryo.html` を生成する |
| `verify_kyuryo.py` | `kyuryo.html` の計算式を node で動かし、基礎控除額表の全区分・表の外の決まり・計算例と一致するか確かめる |
| `extract_jutaku_limit.py` | 住宅扶助の上限の表をPDFから読み取り、公式の数字と照合して `data/jutaku_limit.json` を作る |
| `gen_hogohi_tool.py` | 級地・経過的加算・基準額・住宅扶助の上限を `hogohi.template.html` に埋め込んで `hogohi.html` を生成する |
| `extract_jikan.py` | 社会生活基本調査の表から `data/jikan_r3.json` を作る（全区分の合計が24時間になるか確かめる） |
| `gen_hima_tool.py` | `data/jikan_r3.json` を `hima.template.html` に埋め込んで `hima.html` を生成する |
| `gen_anti.py` | `data/anti.json` から `anti.html` と `anti-kaeshi.html` を生成する。件数・順位・割合はここで数え、合計と内訳が合わないときは止まる |
| `gen_chokin_tool.py` | 級地・経過的加算・基準額・住宅扶助の上限を `chokin.template.html` に埋め込んで `chokin.html` を生成する |
| `verify_chokin.py` | `chokin.html` の生活扶助の計算が `hogohi.html` と同じでモデル世帯54通りと一致するか、残せる額の判定の境目が正しいかを確かめる |
| `verify_blacklist.py` | `blacklist.html` の計算式を node で動かし、7年・5年の決まりどおりの年月と、同じ月に消える機関の表示・「今月ごろ」の境目が正しいか確かめる |
| `gen_shitsugyo_tool.py` | 失業給付の決まり・級地・基準額・住宅扶助の上限・基礎控除額表を `shitsugyo.template.html` に埋め込んで `shitsugyo.html` を生成する |
| `verify_shitsugyo.py` | 給付日数の表をハローワークの写しから読み直して照合し、1日の額が上限・下限と一致して途切れないか、生活扶助・基礎控除が他のツールと同じか確かめる |
| `gen_tamerai_tool.py` | `data/hosoku.json` のためらう理由と、級地・基準額・住宅扶助の上限を `tamerai.template.html` に埋め込んで `tamerai.html` を生成する |
| `verify_tamerai.py` | `tamerai.html` の生活扶助の計算が `hogohi.html` と同じでモデル世帯54通りと一致するか、線より下かどうかの分け方の境目、資料とツールに書いた数字・引用が `data/hosoku.json` と合っているかを確かめる |
| `gen_naiwake_quiz.py` | `data/naiwake.json` のクイズを `naiwake-quiz.template.html` に埋め込んで `naiwake-quiz.html` を生成する |
| `verify_naiwake.py` | 解説とクイズの数字を、国の表の件数から計算し直して確かめる（原本の割合・自分で計算した割合・100世帯の図の合計・引用・クイズの正解が1つに決まるか） |
| `gen_nokoseru_tool.py` | `data/kiso_kojo.json` の基礎控除額表と `data/nokoseru.json` の就労自立給付金の決まりを `nokoseru.template.html` に埋め込んで `nokoseru.html` を生成する |
| `verify_nokoseru.py` | 引用が通知の写しに入っているか、解説の引用と数字、ツールの表が data と同じかを確かめ、基礎控除と就労自立給付金の答えの表を出す（Playwright で突き合わせる） |
| `gen_motsu_tool.py` | `data/shitsugyo_hoken.json` の失業期間別の割合・待期・給付制限を `motsu.template.html` に埋め込んで `motsu.html` を生成する |
| `verify_hoken.py` | 引用と件数が写しに入っているか、計算した数字（175万人・24.4%・約132万人）、解説の数字とツールの埋め込みが data と合うかを確かめ、試算の答えの表を出す（Playwright で突き合わせる） |
| `gen_ai2040_tool.py` | `data/ai_shitsugyo.json` の経産省の表を `ai2040.template.html` に埋め込んで `ai2040.html` を生成する（列の数・47都道府県がそろっているかも確かめる） |
| `verify_ai_shitsugyo.py` | 引用と件数が写しの本文にそのまま入っているか、経産省の表を写しのPDFから読み直して data と全部一致するか、解説の数字とツールに埋め込んだ表が data と合うかを確かめる |
| `research_titles.py` | `data/research_keywords.json` の検索語と参考チャンネルで、他のチャンネルの動画を集めて再生数の多い順に並べる（yt-dlpだけ使う。ショートと自分のチャンネルは除く。ニュース番組は別枠） |
| `extract_houritsu_law.py` | e-Govから生活保護法・行政不服審査法の条文を取得して `data/houritsu_law.json` を作る |
| `gen_houritsu_tool.py` | `data/houritsu.json` を `houritsu.template.html` に埋め込んで `houritsu.html` を生成する |
| `gen_houritsu_setsumei.py` | `houritsu-base-head.html`（見た目）と `houritsu-setsumei.body.html`（本文）から `houritsu-setsumei.html` を生成する |
| `verify_houritsu.py` | 資料とツールの引用（資料19件・ツール26件）が、条文の取得結果・通知の写しに（中略）以外そのまま入っているか、埋め込みデータ・リンク・計測を確かめる |
| `extract_tokubetsu_kijun.py` | `jutaku_limit_2015_source.pdf` の別表2（特別基準額）を読み取り、限度額の表と地域の並び・率（1.3〜1.8倍）を照合して `data/tokubetsu_kijun.json` を作る |
| `gen_hikkoshi.py` | `data/hikkoshi.json`・級地・家賃の上限・特別基準額を `hikkoshi-setsumei.template.html` と `hikkoshi.template.html` に埋め込んで、引っ越し費用の解説とツールを生成する |
| `verify_hikkoshi.py` | 18の場合と引用の原文が実施要領の原本PDF（2段組みを左右に分けて読む）にそのままあるか、資料の引用・金額の例（長崎市141,000円・東京23区209,400円）が元データと合うかを確かめる |
| `extract_fuyu.py` | 告示のページから冬季加算・期末一時扶助・地区の区分を読み取り、`chiiki.json`・実施要領の新旧対照表・基準部会の数字と照合して `data/fuyu.json` を作る |
| `gen_fuyu.py` | `data/fuyu.json`・級地を `fuyu-setsumei.template.html` と `fuyu.template.html` に埋め込んで、冬の上乗せの解説とツールを生成する |
| `verify_fuyu.py` | 解説の引用が告示・実施要領・基準部会の原本にそのままあるか、金額の例が元データと合うか、ツールの計算を node で動かして同じ額になるかを確かめる |
| `extract_teishi_law.py` | e-Govから生活保護法 第8条・第26条を取得して `data/teishi_law.json` を作る |
| `gen_teishi.py` | ツール `teishi.template.html` の計算（CALC-START〜END）を解説にも同じものとして埋め込み、解説の金額は node で動かして差し込んで、止まる目安の解説とツールを生成する |
| `verify_teishi.py` | 引用が条文・実施要領の原本にそのままあるか、計算が貯金の境目しらべ・給料いくら残るしらべと同じか、止まる目安が1円ずつ数えた値と一致するか（240世帯・目安以上はずっと保護費0）、解説の金額が独立計算と合うかを確かめる |
| `gen_kuruma.py` | `data/kuruma.json` から、車の解説（引用を差し込み）とツール（データを埋め込み）を生成する |
| `verify_kuruma.py` | 引用が実施要領の原本PDF・厚労省ページの写しにそのままあるか、条件の数と番号（通勤4つ・通院5つ×2・買い替え4つ）が原本と合うか、ツールの埋め込みデータが `data/kuruma.json` と同じかを確かめる |
| `gen_nenkin.py` | `data/nenkin.json`・級地・基準額・家賃の上限を `nenkin-setsumei.template.html` と `nenkin.template.html` に埋め込んで、年金と生活保護のくらべの解説とツールを生成する（計算と共通の見た目は `teishi.template.html` から取る） |
| `verify_nenkin.py` | 引用が原本の写しにそのままあるか、ツールの計算が止まるラインしらべと同じか、モデル世帯（高齢単身65歳・75歳）と1円単位で一致するか、資料の金額が計算し直した額と合うかを確かめる |
| `verify_hogohi.py` | `hogohi.html` の計算式を node で動かし、資料4のモデル世帯54通りと1円単位で一致するか確かめる |
| `xlsx_read.py` | openpyxl なしで xlsx を読む（ふりがなは除く） |
| `extract_nukedasenai.py` | 被保護者調査の表の写しから `data/nukedasenai.json` を作る（見出しの並び、理由の和と総数、年齢・期間の和が合うかを確かめる） |
| `verify_nukedasenai.py` | `nukedasenai-setsumei.html` の数字が `data/nukedasenai.json`・基礎控除額表と合うか、引用が国保法・国民年金法の条文（e-Govの法令JSON）と同じかを確かめる |
| `extract_chiiki.py` | 物価・家計調査・冬季加算・環境省のごみの表から `data/chiiki.json` を作る（市区町村名が級地の表と1,741件すべて一致するか、都道府県ごとの件数が表の合計と合うかを確かめる） |
| `rank_chiiki.py` | `data/chiiki_rank.json` を作る（6つの物差しと順位） |
| `gen_chiiki.py` | `chiiki.template.html`・`chiiki-setsumei.template.html` から `chiiki.html` と `chiiki-setsumei.html` を生成する。資料の数字は全部データから差し込む |
| `verify_chiiki.py` | ツールの計算式が `hogohi.html` と同じか、全年齢×全級地の生活扶助・52都市の全順位が `rank_chiiki.py` と一致するか、資料に差し込み忘れがないかを確かめる |

---

## 配信1回ぶんの作りかた（毎回この順番）

配信のたびに、**資料を1つ・ツールを1つ**作り、最後に**概要欄の文面**まで用意する。ここまでで1セット。

### 1. 調べる
- 過去に同じ話題を扱っていないか、チャンネルの動画を確認する（`yt-dlp --flat-playlist` で一覧、自動字幕を落として中身を確認）。**過去の発言と矛盾させない**。触れていたなら「あのとき推測で止めた部分に根拠を出す続編」として組み立てる
- 数字と条件は**公的な一次資料**（厚労省・総務省・法令）にあたる。報道は補助
- PDFは `pdftotext -layout` でテキストを取る。読めないときは高解像度で画像化して読む

### 2. 資料を1つ作る（解説ページ）
- 話の筋をそのままページの並びにする。配信では上から順にスクロールして見せる
- 中身の型は「作るときのきまり」の節を参照

### 3. ツールを1つ作る（視聴者が試せるもの）
- 「自分の場合はどうなのか」を、選ぶだけで出せるもの
- 配信では**未選択の状態から操作して実演**する。だから初期状態で結果を出さない
- 元データは `data/` に、生成スクリプトは `scripts/` に置く。**ローカルに残さない**

### 4. 概要欄の文面を用意する
リンクは**資料1つ・ツール1つだけ**。多いと押されない。

```
▼ 配信で見せた資料
（資料のタイトル）
https://ailiber1.github.io/seikatsuhogo/◯◯.html

▼ （ツールで何ができるか）
https://ailiber1.github.io/seikatsuhogo/◯◯.html
```

### 5. 一覧に追加する
`hub-items.js` の `ITEMS` に**1行**足す（`index.html` は触らない）。これで過去のものも辿れる。
- `kind` は `"tool"`（ツール）か `"doc"`（解説）、`kw` は検索用の言葉（「家賃」「バレる」など、視聴者が打ちそうなことば）
- 新しく足したものだけ `isNew:true` にし、古くなったら外す
- そのツール・解説を説明する動画をページに置いたら、そのカードに `video:true` を付ける（「▶動画あり」が出る）。まとめページに動画そのものは置かない（YouTube APIは使わない）
- 関係のない近況の動画などは入れない。**そのツール・解説を説明している動画だけ**

### ページどうしをつなぐ（内部リンク）
- 新しい資料・ツールを足したら、`related.js` の `RELATED` に「そのページ → 関連させるページ（最大4つ）」を足し、**相互に張るなら相手側にも足す**。`python3 scripts/count_snippet.py` で全ページに部品が入る
- 本文の中の内部リンク（`<a href="xxx.html">`）は**鍵付きのページにも最初から張ってよい**。`hub-items.js` で `locked:true` のあいだは、自動で「🔐 配信で公開予定のページ」になって押せない。鍵（`locked:true`）を消せば、本文のリンクも「あわせて読みたい」も自動で押せるようになる
- いま開いているページ自体が鍵付きのときは、鍵付きページどうしのリンクは押せる（配信前の確認用）
- 生成ページ（`gen_*.py`）の中で変数名 `ITEMS` は使わない（`hub-items.js` と衝突する）

### 動画をページに置く
ページの「こういう方へ」の枠の下に、次の1行を置く。ファイルの末尾に `<script src="video-embed.js" defer></script>` も1回置く。
```html
<div data-yt data-id="動画ID" data-title="動画の題名" data-label="動画でも解説しています"></div>
```
- 最初は絵（サムネイル）だけ出て、押すと `youtube-nocookie.com` で読み込む。ページを開いただけでは動画側に読み込みに行かないので、「Cookieを使わない」の説明と両立する（サムネイル画像だけは開いた時点でYouTubeの画像サーバーから取得する）
- **予約投稿中・限定公開・非公開の動画は入れない。公開されてから足す**（公開前のIDを入れると、リスナーには再生できない動画が出てしまう）
- 動画IDは、公開状態と埋め込み許可を確認してから入れる（`yt-dlp --skip-download --print "%(availability)s %(playable_in_embed)s" URL` で `public True` なら可。あるいは `curl "https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json"` が200なら可）

## 作るときのきまり

### 見た目
- **常に白基調。ダークモードへの切り替えはしない。** 配信者の画面と視聴者の画面で見え方を揃えるため
- **濃い色で塗りつぶさない。** 薄い面＋左の線で表す。強い色面は怪しく見える
- 配色（そのまま使う）:
  ```
  --ground:#ffffff; --panel:#fafbfc; --ink:#242c36; --sub:#5f6a77;
  --navy:#2b5d8f; --navy-soft:#eef3f8; --on-navy:#ffffff;
  --ok:#2a7355; --ok-bg:#f1f7f4; --ng:#a4483c; --ng-bg:#fdf3f1;
  --line:#e2e7ec; --line-soft:#f0f3f6;
  ```
- 見出しは明朝、本文はゴシック。Webフォントは読み込まない（表示が遅れるため）

### 組み立て
- 冒頭に**「このページは、こういう方へ」**を置き、誰向けかを一目で分かるようにする
- そのすぐ下に**結論**を大きく出す
- 公的資料は**原文をそのまま引用**し、**元の資料へのリンク**を添える
- **これまでの資料・ツールで関係するものは、本文の該当箇所に内部リンクで紹介する**（まとめサイトの別のページも見てもらうため）。作る前に `hub-items.js` を見て話題が重なるページを探し、相対パスで「→ 〇〇も見る」のように文の流れの中に置く。鍵付きのページは公開済みか確かめてから
- 仕組みの説明にはインラインSVGの図を使う（画像にしない）
- 末尾に**根拠資料の一覧**と**読むときの注意**（限界・確認日）
- いちばん最後に、**全ページ共通で**「作成：リベル_Liber（YouTubeチャンネル）」の1行を置く（リンク先はチャンネルのURL、中央寄せ・14px・太字、上に細い線）。既存ページの末尾（`hogohi.html` など）と同じ書き方にそろえる。生成スクリプトで作るページは、ひな形にも入れる

### ツール
- **開いた直後は結果を出さない。** 配信で使い方を実演するため
- ただし空の画面にはせず、「上で◯◯を選ぶと、ここに△△が出ます」という案内を出す
- プルダウンの先頭は「選んでください」。2段目は1段目が未選択のあいだ押せないようにする
- 入力内容は**ブラウザの中だけで処理し、外部に送信しない**

### 利用回数の計測（全ページ必須）
- GoatCounter（アカウント `liber-seiho`、無料・Cookieなし）で、**ページが開かれた回数**と、ツールで**結果が出た回数**だけを数える。入力した内容は送らない
- 新しいページを作ったら `python3 scripts/count_snippet.py` を実行する（全 .html に計測を入れる。入っていれば何もしない）。生成スクリプト（`gen_*.py`）は自動で入れる
- ツールは、結果を最初に出すところで `if (window.gcUse) gcUse('ツール名');` を呼ぶ（同じ画面では1回だけ数える）。GoatCounter では「利用/ツール名」として出る
- 注意書きの「どこにも送信していません」の後に「ページが開かれた回数と結果が出た回数だけは、Cookieを使わず、個人を特定しない方法で数えています。」を入れる
- 自分の利用を数えないようにするには、使うブラウザごとに一度だけ https://ailiber1.github.io/seikatsuhogo/#toggle-goatcounter を開く
- 読み取り用の鍵はリポジトリに入れない（Mac のキーチェーン `goatcounter-liber` にだけ保存）

### リスナーの結果の保存（暇人スキャンだけ・2026年9月30日にユーザーが決定）
- 「ほかのリスナーとくらべる」ために、スキャンした内容を**名前なしで**保存する。保存するのは 性別・年代・働いているか・生活保護（受けている/検討中/受けていない/答えない）・6項目の時間 と保存時刻だけ。名前・住所・都道府県・IPアドレス・端末の情報は保存しない
- 同じブラウザからは**最初の1回だけ**保存する（ブラウザの localStorage に印を残す。2回目からは判定だけ出す）。1人が何度も押して平均が偏らないようにするため（2026年9月30日ユーザー決定。1日1回だと毎日試す人が重複して数えられるので変更）
- 保存先: Firebase Realtime Database（プロジェクト `seikatsuhogo`、無料のSparkプラン・課金なし）`/jikan/r`
- ルール（`database.rules.json`）: 新しい記録の追加だけ可（書き換え・削除は不可）、項目と値の範囲を検査、6項目の合計がちょうど1440分、全体で1秒に1件まで。記録の一覧は誰でも読める（集計をブラウザで計算するため）
- ルールを変えたら `firebase deploy --only database`。テストで書いた記録は `firebase database:remove /jikan/r/<id>` で消す
- **抜け出せない理由アンケート（`nukedasenai.html`・2026年10月28日にユーザーが依頼）**も同じ考え方で保存する。保存するのは「あなたは（受けている j／前に受けていた m／受けていない n）」と「いちばんの理由（1〜6）」と保存時刻だけ。保存先は `/nukedasenai/r`、同じブラウザからは最初の1回だけ、ルールは暇人スキャンと同じ形（追加だけ・項目と値の検査・全体で1秒に1件まで・一覧は誰でも読める）
- ほかのツールは今までどおり「入力は外部に送信しない」

### 事実の扱い
- 数字と条件は**公的な一次資料**（厚労省・総務省・法令）にあたる
- 推論した部分は「試算」と明記し、原文にある数字と区別する
- 各ページに**確認日**を書く

---

## 更新のしかた

```
gh repo clone Ailiber1/seikatsuhogo
# 編集して
git add -A && git commit -m "…" && git push
```

GitHub Pagesに反映されるまで1分ほどかかる。

## 注意

個人が作っているもので、行政の公式ページではない。法律上の助言でもない。

## 関連

特例加算ツールの最初の公開版は `Ailiber1/tokurei-kasan` にある（2026年9月22日の配信で配布済み。URLを壊さないためそのまま残している）。以降の更新はこのリポジトリで行う。
