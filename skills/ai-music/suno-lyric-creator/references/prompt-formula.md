# Suno 提示词与试听修订

写新歌先看第 1、2 节，按曲风选读第 3、4 节。定稿前看第 5 节，遇到具体问题再查第 6 节。字段名、操作说明和资料来源放在可粘贴的提示词之外。

## 1. 把要求放到对应位置

优先把全曲特征、局部变化和禁用项分开。若用户只要一段描述，用自然语言把关键变化写清楚。

| 位置 | 写什么 | 例子 |
| --- | --- | --- |
| Styles | 用英文确定主曲风、速度与律动、核心音色、人声、空间和段落对比 | 主歌贴近耳边轻唱，副歌打开声场，主唱仍在前面 |
| Lyrics | 标出段落，把简短的方括号制作提示放在变化发生前 | 主歌无鼓，副歌第一句以后才进鼓，就在第二句前写 `[Drums enter]` |
| Exclude | 只列用户明确要求全曲排除的元素，不自行扩大范围。没有禁用项就省略 | “全曲不用鼓”填 `drums`。“不要合唱”填 `choir, group vocals`，不顺带禁用所有和声 |
| 创作说明 | 按需写剪辑、试听或操作建议 | 不把模型、版本、订阅、生成设置或镜头指令混进音乐描述 |

### 分栏示例

一首写搬家的轻快小歌。副歌先唱出人物的小得意，伴奏再接住挪沙发的动作。假设用户明确要求全曲不用弦乐组。

**Styles**

```text
Playful Mandarin indie pop at 104 BPM in 4/4. A warm mid-range solo voice sings in short conversational phrases over muted electric guitar and round bass. Keep the room small and the lead dry. Let the drums pick up the rhythm of the repeated words in the chorus.
```

**Lyrics 节选**

```text
[Chorus]
[Voice and muted guitar alone]
房子是租来的
沙发朝哪儿我说了算
[Drums and bass enter]
再往左，再往左
躺下刚好看晚霞
```

**Exclude**

```text
orchestral strings
```

试听时先听“我说了算”能否听清，再听第一次“再往左”是否接到鼓点。若主唱被盖住，先试着把鼓的进入移到第二次“再往左”。保留歌词、速度和唱法，方便比较。

## 2. 人声与纯音乐分支

### 2.1 有人声

先定语言、声部和音区，再挑两到四个能听辨的演唱特征。对唱先写明两人的声线差异，再在交接处标明谁唱。

- `Mandarin female vocals, warm mid-range, intimate close-mic, natural breathing`
- `English male rock vocals, gritty and raw, dynamic live delivery`
- `bilingual duet, contrasting soft and powerful voices, natural phrasing`
- `confident rap vocals, pocketed flow, clear consonants, restrained ad-libs`

把最重要的一次情绪变化落实到声音。选择一种与歌词和结构吻合的处理，用它替换笼统的 `emotional vocals, catchy chorus`。以下是局部写法，按作品另拟。

| 表达意图 | 可写入 Prompt 的表演或编曲动作 |
| --- | --- |
| 话到嘴边又咽下去 | `conversational verses, a brief hesitation before the last word, sparse piano underneath` |
| 一句玩笑终于说出口 | `quick clipped phrasing, a beat of silence before the punchline, drums back on the reply` |
| 一个人的心事变成大家能接唱的话 | `solo lead on the first refrain, backing voices join in unison on the final response` |

优先让副歌的关键字听得清，必要时让和声、鼓花或即兴尾音稍后进入。只写音乐动作，剪辑提示留在创作说明。以上均为设计意图，具体唱法与落点以成品为准。

例如两个人先后接唱，第一位说得急，第二位答得慢。交接时标明声部，一起唱时再标合唱。方括号内使用简明自然语言，具体措辞可以改。

```text
[Verse 1]
[Higher voice, quick and worried]
妈，到了打个电话
这话怎么轮到我说啦
[Lower voice, unhurried reply]
知道啦，知道啦
```

音域受限时，按需要写 `comfortable vocal range`、`low-register delivery` 或 `brief high notes only`。若只想让一行轻声唱，在该行前标注。

### 2.2 纯音乐

Styles 写 `instrumental, no vocals`，明确动机怎样发展、配器何时变化、如何收尾或循环。省略 Lyrics。若用户明确要无词人声，改按人声纹理处理，避免和无人声指令冲突。

## 3. 18 类曲风模板

模板用于结构参考，不要原样套用与主题无关的场景。

### 3.1 Pop

```text
Modern Mandopop with a bittersweet late-night pulse, 96 BPM, 4/4. Close, clear Mandarin female lead in a comfortable middle register. Piano and muted electric guitar trade short answers in the verses. Let the first chorus line stand alone before bass and drums open the room.
```

### 3.2 Rock

```text
Alternative rock at 118 BPM in 4/4. Tense rehearsal-room verses, raw Mandarin male lead with a slight rasp. Bass doubles the overdriven guitar riff. Let the drums break into a full backbeat in the chorus. Strip the bridge down to bass and voice before the guitar solo.
```

### 3.3 Metal

```text
Progressive metal at 132 BPM with shifting meters. Down-tuned guitars and double kick lock into a clipped riff. A clear, forceful lead holds long vowels over the changing pulse. Let the bass carry the riff through a sparse breakdown before the full band returns.
```

只有用户明确允许时才加入极端嗓。

### 3.4 Punk

```text
Pop punk, 178 BPM in 4/4. Pick bass, distorted rhythm guitar and a fast acoustic drum kit in a small club. A breathless lead fires off the verses. The crowd answers just the last two words of each chorus. Half-time bridge, double chorus, hard stop.
```

### 3.5 Folk

```text
Intimate indie folk, 78 BPM in 4/4. A quiet room after the rain. Fingerpicked acoustic guitar, upright piano and brushed percussion. Mandarin female lead with natural breaths and a low conversational delivery. Let the guitar finish each thought. Sing the last refrain almost under the breath.
```

### 3.6 R&B / Soul

```text
Alternative R&B with a slow neo-soul pocket, 76 BPM in 4/4. Rhodes piano, warm sub-bass and muted guitar sit behind a close Mandarin alto. Keep her phrasing slightly behind the beat. Open the chords in the refrain and save the ad-libs for the outro.
```

### 3.7 Hip-Hop / Rap

```text
Modern boom bap at 88 BPM in 4/4, dry drums, an upright bass loop and chopped piano. Mandarin rap with crisp consonants and relaxed syncopation. Two 16-bar verses around an 8-bar hook. Let the beat drop out under the punchline and return on the reply.
```

Trap / Drill 需替换鼓组、BPM pocket 和 808 描述，不要只改名称。

### 3.8 Electronic / EDM

```text
Melodic house, 124 BPM, four on the floor, instrumental, no vocals. Bright synth plucks above deep rounded bass and crisp drums. Carry the opening motif into the first drop. Filter it down to a faint pulse in the break, then answer it in a higher register.
```

### 3.9 Jazz

```text
Cool vocal jazz at 72 BPM in 4/4, relaxed swing in a small room. Upright piano, double bass, brushes and muted trumpet. A conversational English alto leans behind the beat. Keep the A sections close, brighten the bridge, and leave space for the trumpet after the AABA head.
```

### 3.10 Blues

```text
Chicago electric blues, 92 BPM in 12/8. Electric guitar, harmonica, Hammond organ and a slow shuffle. A weathered lead delivers the second A line with a hint of laughter. The guitar answers the B line at the end of each twelve-bar verse.
```

### 3.11 Country / Americana

```text
Americana country ballad, 84 BPM in 4/4. Acoustic guitar and brushed snare under an unhurried English lead. Let pedal steel answer the title line. Keep the last chorus close and plain, with a single Telecaster turnaround after the voice falls silent.
```

### 3.12 Reggae / Ska

```text
Roots reggae at 78 BPM in 4/4. A deep melodic bass line leads the one-drop groove with organ bubbles and clipped offbeat guitar. Warm, laid-back singing and a short call-and-response refrain. Leave a bar of dub delay between the last call and its answer.
```

### 3.13 Latin

```text
Romantic bachata at 126 BPM in 4/4. Requinto and rhythm guitars, güira, bongo and bass. Two warm Spanish voices trade short phrases with light syncopation. Let the requinto answer each solo before both voices meet in the chorus.
```

使用 Salsa、Bolero、Tango、Bossa Nova 或 Reggaeton 时，必须替换具体节奏和核心配器。

### 3.14 Classical / Orchestral

```text
Neo-classical chamber music at 68 BPM in 3/4, instrumental, no vocals. A quiet piano motif passes to clarinet and divides between the strings. Broaden the dynamics for the reprise, then let the piano finish alone in a resonant hall.
```

### 3.15 Cinematic / Soundtrack

```text
Cinematic fantasy game cue, 90 BPM, shifting between 6/8 and 4/4, instrumental, no vocals. A solo wooden flute introduces the theme in a narrow space. Strings and horns widen the theme as the landscape opens up. Let the percussion fall away into an unresolved transition.
```

### 3.16 Ambient / Experimental

```text
Dark ambient soundscape in free time, instrumental, no vocals. A low analog drone, bowed metal and distant prepared piano in an empty station. Stretch the piano decay into a soft granular texture. Let the drone recede first, leaving a single metallic resonance.
```

### 3.17 World / Regional

```text
Contemporary Celtic folk, 104 BPM in 6/8. Fiddle and low whistle trade phrases above acoustic guitar and bodhrán. An English lead sings with a clear, unforced tone and light ornaments. Bring both instruments together in the final dance refrain.
```

将 `Celtic` 替换为其他地域时，必须同步更换乐器、节奏与唱法，禁止笼统 `tribal/ethnic`。

### 3.18 Guofeng

```text
Jiangnan guofeng ballad, 76 BPM in 4/4. Sparse pipa and guzheng behind a soft Mandarin lead with clear diction. Let the xiao answer the last syllable of the verse. Widen the refrain with a small string ensemble while the voice stays in its middle register.
```

`pentatonic scale` 仅在子风格需要时使用。戏腔、国风电子、家国、敦煌等应加载各自唱法、节奏和配器。

## 4. 融合与未知曲风

### 4.1 融合公式

```text
<主曲风>, blended with <次曲风> through <明确的一到两项元素>, ...
```

示例：

```text
Alternative R&B blended with restrained guofeng instrumentation through guzheng harmonics and xiao responses, ...
```

规则：

- 主曲风决定结构和 groove。
- 次曲风只贡献明确元素。
- 第三风格最多一个点缀。
- 检查 BPM、拍号、人声和低频逻辑是否冲突。

### 4.2 未知曲风

如果无法直接确认：

1. 保留用户给出的曲风名称。
2. 写出可确认的速度、节奏、配器、地域、年代与人声特征。
3. 选择最近的主曲风作为结构骨架。
4. 不写未经确认的文化或音乐学术语。

格式：

```text
<user genre label>, interpreted as <nearest genre family> with <confirmed traits>, ...
```

## 5. 试听与修订

### 写完提示词

- Styles 通常用 50 到 100 个英文词。简单编制可以更短，复杂段落可以写细。保留能区分这首歌的音色、唱法和关键变化，删掉重复形容词与固定音质后缀。不要用文本承诺母带格式。
- 检查所有字段。全曲禁用的声音不能在局部重新出现。段落前只留有作用的提示。另有专门的设置栏时，不把设置名称和滑杆数值粘进提示词。
- 用户需要操作建议时再谈设置。想贴近已定构思，优先选偏精确的模式，风格漂移时可将 Variety 调至 0 作对照。寻找副歌新唱法时保留歌词，单独试偏探索的模式。长歌声线不稳时可比较 Max Mode，须考虑额外点数。选项以实际界面为准。

### 有成品后

先不看词听一遍，记录最容易复述的一句和情绪真正变化的位置。再看词复核。比较两版时，固定其余条件，一轮只改一个因素。保留听感更接近目标的版本，别把一次差异归结为固定规律。

| 要判断什么 | 重点听哪里 | 下一轮先试什么 |
| --- | --- | --- |
| 中文咬字 | 对照首遍和末遍副歌同一句的字头、尾字、多音字和专名。自动字幕有误时先核对人声 | 保留完整词组，调整换行和气口。未经允许别把原词改成谐音字 |
| 演唱是否可信 | 同样的字第二次为什么换了语气？是人物变了，还是每句都在同样的位置颤音、拖腔？ | 保留自然的一遍，改另一遍的力度或停连 |
| 副歌是否有记忆点 | 关掉画面还能否复述原句？重音是否落在关键词上？ | 词太密且允许改词时先减字。伴奏遮字就试着延后和声。一次选一项 |
| 对唱是否清楚 | 换人后的第一个字由谁唱，是否过早合唱 | 把声部提示移到应答前，先只检验一次交接 |
| 片段能否剪用 | 从入点连听到尾字，再接回开头。检查弱起、停顿、鼓点和相邻人声是否被截断 | 优先挪剪点。必须精确到秒时按成品剪辑，别靠文字要求精确静音 |

只改页面显示的文字用 Edit Displayed Lyrics。要改实际唱词用 Edit Lyrics。要重做一段编曲或唱法可用 Replace Section。保留原版，复听改动处及两侧的接缝，确认没有破坏喜欢的乐句。没有成品时只提供建议，不报告试听结果。

## 6. 故障排查

### 人声生硬或演唱千篇一律

- 若朗读就别扭，先检查语序、重音和换气。用户只允许改 Prompt 时保留原词，调整分句、速度感或伴奏密度。
- 若每句都以相同力度唱满，指出哪句要收、哪句放开，或让一句话单独露出来。删掉互相冲突的唱法词。
- 按曲风保留有意的修音和电子质感。气声、沙哑、破音与呼吸声只在人物和表演需要时使用。

### 曲风、结构或配器偏离

- 曲风模糊时，删去泛化的 `catchy pop`，写出可辨认的律动和主奏。检查是否从其他模板带入了无关音阶、唱法或乐器。
- 结构不符时，按曲风检查说唱小节、舞曲铺垫与 Drop、爵士或蓝调曲式、器乐动机发展或氛围音色变化。
- 配器混浊时，先分清谁负责主旋律、和声、节奏和低频。可精简到三至五个核心音色，极简作品按需更少，管弦按乐器组描述。
- 纯音乐混入人声时，保留 `instrumental, no vocals`，删除其他引入合唱、人声采样或吟唱的描述。

## 资料依据

- [官方模型说明](https://help.suno.com/en/articles/15140993)介绍方括号制作提示和对唱控制。[生成设置](https://help.suno.com/en/articles/13924481)与[排除项说明](https://help.suno.com/en/articles/3161921)区分界面设置和创作内容。
- [显示歌词](https://suno.com/release-notes/edit-lyrics-are-available-from-within-the-song-page)、[更改演唱文本](https://help.suno.com/en/articles/15021953)和[替换段落](https://help.suno.com/en/articles/3271873)对应不同操作。
- [创作者的分栏实践](https://jackrighteous.com/blogs/guides-using-suno-ai-music-creation/where-to-put-your-suno-prompt-guide)供写法参考。示例、字数和试听方法是创作建议。实际效果以成品为准。
