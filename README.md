# 腕上单词 1.3.0

在 AstroBox 中选择本地安装，导入 com.jojo.pocketwords.release.1.3.0.rpk 即可。全部发音、音标和释义均在包内。音频文件较多，请保持设备连接直至安装完成。

- 点英文或音标重听，点击中文选项作答。正确后停留 600 毫秒，答错后点底部进入下一题。
- 左滑进入设置页。开启自动朗读后返回即可听当前未作答的词，以后每道新题自动读一次。默认为关。
- 亮屏时长从最近一次触摸或换题计时，默认 20 秒。时间到后解除应用常亮，系统决定实际熄屏时间。应用离开前台会停止朗读，解除常亮。
- 设置页保留进度、统计和错词复习。向右滑或点击下方返回。浏览器预览嵌入相同的 MP3，亮屏功能仅在手表上生效。

## 数据和构建

deck.tsv 的四列依次为单词、第一释义、英式音标、第二释义或辅助说明。以 https://github.com/pluto0x0/word3500 为底表，参考 https://github.com/KyleBing/english-vocabulary 的分级词表并人工修订，过滤初级词、补充进阶词共 2000 个。见 src/common/NOTICE.txt。每词选一组读音，合成语音对多音词的读法可能与所列音标有出入。

Node 20 下执行 npm ci 和 node test.cjs。使用小米 AIoT-IDE 创建发布签名，或在 sign/release 放入自己的 private.pem 与 certificate.pem 后执行 npx aiot release。源码不包含签名私钥。

src/common/voice 下的 0.mp3 至 1999.mp3 与 deck.tsv 行号从零开始对应。附带已经生成的发音和音标图，无需重新合成。若改词，在装有 Daniel 英式语音的 macOS 上，使用新的空目录 speech 保存中间文件，执行 python3 speak.py。使用 Python 3.9、Pillow 和 lameenc 运行 prepare.py 与 encode.py（重新合成前先移走旧 MP3）。每组 20 个单词的第一释义需互异。更换顺序需要更新进度存储键。python3 preview.py 在上级 outputs 目录生成独立的 HTML 预览。
