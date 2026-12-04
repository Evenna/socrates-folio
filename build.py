import os
from build_head import HEAD
from build_svg import IA_SVG, TECH_SVG, ELENCHUS_SVG

FOOT = lambda l, r: f'<div class="foot"><span>{l}</span><span>{r}</span></div>'

P1 = r"""
<section class="page">
  <div class="cover-shot"><img src="assets/shots/home.jpg" alt=""></div>
  <div class="cover-left">
    <div class="eyebrow"><i></i>SELECTED WORK · 2026</div>
    <div class="logo">Dear Socrates<span>苏格拉底请回答</span></div>
    <div class="tagline">把两千五百年的思想，<br>做成一个会反问你的人。</div>
    <div class="cover-mid">
      <div class="k">项目档案 / INDEX</div>
      <div class="role"><span>类型</span>AI 对话产品 · 网页应用</div>
      <div class="role"><span>规模</span>251 位人物 · 7 座辩论厅 · 28 场公开辩论</div>
      <div class="role"><span>角色</span>产品设计 · 交互设计 · 前端与 Worker 实现</div>
      <div class="role"><span>在线</span>dear-socrates.pages.dev</div>
    </div>
  </div>
  <div class="cover-foot">
    <b>张一文</b>　清华大学美术学院 · 艺术与科技<br>
    导师 付志勇　|　2026
  </div>
  <div class="foot"><span>DEAR SOCRATES</span><span>01</span></div>
</section>
"""

P2 = r"""
<section class="page">
  <div class="pad">
    <div class="head">
      <div class="bar"></div>
      <div><h2>研究背景</h2><div class="en">Why a question, not an answer</div></div>
      <div class="no">02</div>
    </div>
    <div class="p2">
      <div>
        <div class="lead">一个人带着困惑来，通常不缺答案，<em>缺一个会继续追问的人</em>。<br>
        两千四百年前，苏格拉底在雅典街头做的正是这件事：先承认自己不知道，再把你以为想清楚的地方，
        一个问题一个问题问松。</div>

        <div class="sec" style="margin-top:6mm">
          <div class="n">01</div>
          <div>
            <h3>问题 —— 对话式 AI 把「回答」当成了终点</h3>
            <p>今天的产品都在抢答题速度。研究里有一个反复出现的现象：系统越像专家，人越容易关掉自己的判断。
            安慰来得很快，困惑却没有被真正想清楚。而一个总是顺着你说话的名人，比一个中立的机器人更容易被相信 ——
            这正是「先贤光环」带来的过度依赖风险。</p>
          </div>
        </div>

        <div class="sec">
          <div class="n">02</div>
          <div>
            <h3>方法 —— 把反诘做成可以点的界面</h3>
            <p>elenchus（反诘法）不是一种文风，而是一种交互结构：接住你的前提，重述它，找一个反例，
            再把判断还给你。项目把它拆成四个动作，落在每一次回答、每一张人物卡、每一场辩论的流程里，
            而不是写在一句「我们要启发你」的 slogan 上。</p>
          </div>
        </div>

        <div class="sec">
          <div class="n">03</div>
          <div>
            <h3>立场 —— 不提供安慰，提供可以反驳的对话</h3>
            <p>251 位人物不是 251 套皮肤，而是 251 套彼此冲突的价值系统。苏格拉底会让你不安，
            第欧根尼会嘲笑你，香奈儿只关心你够不够自由。产品不替你选，只让你听见不止一种活法，
            并且允许你反驳他们。</p>
          </div>
        </div>
      </div>

      <div>
        <div class="lit">
          <div class="src">Shanahan et al. · Nature, 2023</div>
          <div class="say">「与大模型对话，本质是角色扮演。」</div>
          <div class="use"><b>我用它做什么</b>　人设不是装饰，而是模型行为的一部分。所以每个人物都要写明边界：
          能说什么、不能说什么、什么时候该承认不知道。</div>
        </div>
        <div class="lit">
          <div class="src">Buçinca et al. · CSCW, 2021</div>
          <div class="say">「先让人自己判断，再看 AI 建议，能显著降低过度依赖。」</div>
          <div class="use"><b>我用它做什么</b>　首页只留一个输入框。问题必须由你先写出来，答案才出现。</div>
        </div>
        <div class="lit">
          <div class="src">Du et al. · ICML, 2024</div>
          <div class="say">「多智能体辩论能提升事实性与推理。」</div>
          <div class="use"><b>我用它做什么</b>　群贤论道不是热闹，是把分歧当作方法：各自独立作答，
          再由主持人整理共识与张力。</div>
        </div>
        <div class="lit">
          <div class="src">Nass &amp; Moon · 2000</div>
          <div class="say">「人会不自觉地用社会规则对待计算机。」</div>
          <div class="use"><b>我用它做什么</b>　既然人会把 AI 当人，那就必须为「像人」承担后果：
          语气、停顿、拒绝回答的方式，都是设计对象。</div>
        </div>
      </div>
    </div>

    <div class="stat">
      <div><b>251</b><span>位人物 / FIGURES</span></div>
      <div><b>18</b><span>个领域 / FIELDS</span></div>
      <div><b>5</b><span>类意图 / INTENTS</span></div>
      <div><b>7</b><span>座辩论厅 / HALLS</span></div>
      <div><b>28</b><span>场公开辩论 / DEBATES</span></div>
      <div><b>1</b><span>个网页应用 + 1 个 API</span></div>
    </div>

    <div class="rq"><b>Research question</b>
      当 AI 用历史人物的口吻说话时，人会更容易相信它，还是更容易反驳它？
    </div>
  </div>
  <div class="foot"><span>DEAR SOCRATES · RESEARCH BACKGROUND</span><span>02</span></div>
</section>
"""

P3 = f"""
<section class="page">
  <div class="pad">
    <div class="head" style="margin-bottom:5mm">
      <div class="bar"></div>
      <div><h2>网页架构</h2><div class="en">Information &amp; system architecture</div></div>
      <div class="no">03</div>
    </div>
    {IA_SVG}
    <div class="dgm-cap"><b>① 信息架构</b>
      三条入口汇成两个动作：私密的一对一，和公开的圆桌与广场。广场产出的判词进入故事，
      成为下一个人提问的参照 —— 产品因此是一个闭环，而不是五个并列的页面。</div>
    {TECH_SVG}
    <div class="dgm-cap" style="margin-bottom:0"><b>② 系统架构</b>
      一个单文件前端，一个 Worker。所有生成都发生在服务端，密钥不进浏览器；辩论、判词与已发布的故事
      落在 KV 里，可以被直接读成网页。</div>
    <div class="princ">
      <div><h4><i>A</i>单一入口</h4><p>首页只有一句话和一个输入框。所有复杂的分支（荐师、牌阵、圆桌）
        都在用户写下问题之后才出现。</p></div>
      <div><h4><i>B</i>双通道</h4><p>私密的一对一负责「被理解」，公开的广场负责「被挑战」。
        两条通道共用同一套人物与人格数据。</p></div>
      <div><h4><i>C</i>可追溯</h4><p>每一场辩论都能回到具体的人、具体的轮次与判词。
        生成内容不是黑箱，而是一份可以被反驳的记录。</p></div>
    </div>
  </div>
  <div class="foot"><span>DEAR SOCRATES · ARCHITECTURE</span><span>03</span></div>
</section>
"""

P4 = r"""
<section class="page">
  <div class="pad">
    <div class="head">
      <div class="bar"></div>
      <div><h2>界面 Ⅰ · 从一个问题开始</h2><div class="en">From a question to a council</div></div>
      <div class="no">04</div>
    </div>

    <div style="display:grid;grid-template-columns:1fr 98mm;gap:8mm">
      <div>
        <div class="shot" style="height:99mm"><img src="assets/shots/home.jpg" alt=""></div>
        <div class="cap"><i>01</i><b>首页</b>标题不解释产品，先用一句话把人放回自己的处境里：
          Bring the question that keeps you up at night. 二十五个世纪在听。</div>
      </div>
      <div>
        <div class="shot" style="height:62mm"><img src="assets/shots/deck.jpg" alt=""
             style="object-position:50% 45%"></div>
        <div class="cap"><i>02</i><b>牌阵</b>推荐不是列表，是发牌。四张足够形成对照，又不至于让人选择瘫痪。</div>
      </div>
    </div>

    <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8mm;margin-top:auto;
                padding-top:4mm;border-top:.25mm solid var(--line)">
      <div><div class="k" style="margin-bottom:1.6mm">意图分类</div>
        <p class="sm">问题先被归入职业 / 关系 / 成长 / 创作 / 学习五类，再按领域加权映射到知识领域；
        虚构人物在严肃职业问题上会被降权。</p></div>
      <div><div class="k" style="margin-bottom:1.6mm">为什么是四张</div>
        <p class="sm">多于四张，人会开始比较标签而不是听观点；少于四张，构不成真正的分歧。
        牌面只给姓名、身份、一句判词。</p></div>
      <div><div class="k" style="margin-bottom:1.6mm">接着去哪</div>
        <p class="sm">点开一张牌进入一对一；也可以带着整副牌进圆桌，让四个人在同一张桌子上说话。</p></div>
    </div>
  </div>
  <div class="foot"><span>DEAR SOCRATES · INTERFACE 01</span><span>04</span></div>
</section>
"""

P5 = r"""
<section class="page">
  <div class="pad">
    <div class="head">
      <div class="bar"></div>
      <div><h2>界面 Ⅱ · 被追问，以及一张桌子</h2><div class="en">One to one, and the round table</div></div>
      <div class="no">05</div>
    </div>

    <div style="display:grid;grid-template-columns:1fr 103mm;gap:8mm">
      <div>
        <div class="shot" style="height:99mm"><img src="assets/shots/chat.jpg" alt=""></div>
        <div class="cap"><i>03</i><b>人物页</b>左边是他的一生，右边是你的问题。时间轴让人先看见这个人的来处，
          再决定要不要听他的判断。</div>
      </div>
      <div>
        <div class="shot" style="height:64mm"><img src="assets/shots/roundtable.jpg" alt=""></div>
        <div class="cap"><i>04</i><b>圆桌</b>四到六个人，各自作答，最后由主持人写下共识、张力与下一步。</div>
      </div>
    </div>

    <div style="display:grid;grid-template-columns:1fr 1fr;gap:8mm;margin-top:auto;
                padding-top:4mm;border-top:.25mm solid var(--line)">
      <div><div class="k" style="margin-bottom:1.6mm">两种话被分开</div>
        <p class="sm">引语是他自己的话，回答才是模型的话。版面上用字号与颜色区分：前者是证据，
        后者是推断。用户不需要读说明书就能看出差别。</p></div>
      <div><div class="k" style="margin-bottom:1.6mm">主持人不是第五个人</div>
        <p class="sm">综合层不复述观点，只做三件事：哪里达成一致、哪里仍在拉扯、下一步可以做什么。
        它没有自己的人设，因此也不被允许站队。</p></div>
    </div>
  </div>
  <div class="foot"><span>DEAR SOCRATES · INTERFACE 02</span><span>05</span></div>
</section>
"""

P6 = r"""
<section class="page">
  <div class="pad">
    <div class="head">
      <div class="bar"></div>
      <div><h2>界面 Ⅲ · 广场与公开的困惑</h2><div class="en">The agora, and stories told in public</div></div>
      <div class="no">06</div>
    </div>

    <div style="display:grid;grid-template-columns:1fr 92mm;gap:8mm">
      <div>
        <div class="shot" style="height:88mm"><img src="assets/shots/hall.jpg" alt=""></div>
        <div class="cap"><i>05</i><b>辩论厅</b>七座厅按领域分开。每座厅有一个当下的议题，
          任何人都可以进入、拉人、发言，最后生成判词。</div>
      </div>
      <div>
        <div class="shot" style="height:60mm"><img src="assets/shots/stories.jpg" alt=""></div>
        <div class="cap"><i>06</i><b>故事</b>真实的提问与对话被整理成可阅读的档案。不是成功案例，
          而是别人如何把一件难事想清楚的记录。</div>
      </div>
    </div>

    <div style="display:grid;grid-template-columns:60mm 60mm 1fr;gap:7mm;margin-top:auto;
                padding-top:4mm;border-top:.25mm solid var(--line);align-items:start">
      <div>
        <div class="shot" style="height:34mm"><img src="assets/shots/advisors.jpg" alt=""></div>
        <div class="cap" style="margin-top:1.4mm"><i>07</i><b>人物库</b>251 位，可搜索。</div>
      </div>
      <div>
        <div class="shot" style="height:34mm"><img src="assets/shots/themes.jpg" alt=""></div>
        <div class="cap" style="margin-top:1.4mm"><i>08</i><b>主题</b>按领域进入广场。</div>
      </div>
      <div>
        <div class="k" style="margin-bottom:1.8mm">公共空间的三条规则</div>
        <p class="sm">① 谁都能进厅，但发言必须对着议题；② 拉人不是拉票，被拉进来的人保留自己的立场；
        ③ 判词不宣布谁赢了，只记录这一轮走到了哪里。故事页承担最后一步：把私人的困惑变成
        别人可以引用的公共文本。</p>
      </div>
    </div>
  </div>
  <div class="foot"><span>DEAR SOCRATES · INTERFACE 03</span><span>06</span></div>
</section>
"""

P7 = f"""
<section class="page">
  <div class="pad">
    <div class="head">
      <div class="bar"></div>
      <div><h2>设计系统</h2><div class="en">A system that stays quiet</div></div>
      <div class="no">07</div>
    </div>

    <div class="ds">
      <div>
        <div class="k">色彩 / COLOR</div>
        <div class="swatches">
          <div><div class="chip" style="background:#0B0A09"></div><span>#0B0A09 底</span></div>
          <div><div class="chip" style="background:#EDE8DF"></div><span>#EDE8DF 字</span></div>
          <div><div class="chip" style="background:#C9A227"></div><span>#C9A227 金</span></div>
          <div><div class="chip" style="background:#8E867A"></div><span>#8E867A 次级</span></div>
        </div>
        <div class="k">字体 / TYPE</div>
        <div style="margin-top:1.6mm">
          <div class="typerow"><span class="lab">DISPLAY</span>
            <span class="serif" style="font-size:6mm;line-height:1">Dear Socrates</span>
            <span class="spec">EB Garamond · Noto Serif CJK</span></div>
          <div class="typerow"><span class="lab">UI TEXT</span>
            <span style="font-size:3mm">Ask the advisors</span>
            <span class="spec">Inter · Noto Sans CJK</span></div>
          <div class="typerow"><span class="lab">NUMERAL</span>
            <span class="num" style="font-size:3mm">251 · 18 · 5 · 7</span>
            <span class="spec">tabular-nums</span></div>
        </div>
        <div class="k" style="margin-top:5mm">规则 / RULES</div>
        <div class="spec-list">
          <div><b>栅格</b><span>12 栏，页边 5.5vw；人物卡固定 4:5，牌阵允许 3° 内旋转。</span></div>
          <div><b>组件</b><span>卡片只有 1px 描边，没有投影；标签是胶囊；输入框只留下划线。</span></div>
          <div><b>图像</b><span>人物统一为半调（halftone）插画，同尺寸、同光线、同景别，不允许风格混用。</span></div>
          <div><b>动效</b><span>发牌 600ms、翻面 800ms，cubic-bezier(.2,.7,.2,1)；不用弹跳，不用视差。</span></div>
          <div><b>无障碍</b><span>正文对比度 ≥ 7:1；所有交互可键盘完成；动效尊重 prefers-reduced-motion。</span></div>
        </div>
      </div>

      <div>
        <div class="k" style="margin-bottom:2mm">交互模型 / THE ELENCHUS LOOP</div>
        <div style="width:88mm;margin:0 auto">{ELENCHUS_SVG}</div>
        <p class="sm" style="margin-top:3mm">每一次回答都被要求走完这四步。接住（不否定你的处境）、
        重述（用他的话把你的问题说一遍）、反问（给出一个你没想到的角度）、归还（把判断还给你，
        而不是替你下结论）。<br><br>
        这也是「不要给建议」这条规则的具体写法：模型可以拒绝替你决定，但不能拒绝回应你。</p>
      </div>
    </div>
  </div>
  <div class="foot"><span>DEAR SOCRATES · DESIGN SYSTEM</span><span>07</span></div>
</section>
"""

P8 = r"""
<section class="page">
  <div class="pad">
    <div class="head">
      <div class="bar"></div>
      <div><h2>学术价值</h2><div class="en">What this artifact can argue</div></div>
      <div class="no">08</div>
    </div>

    <p class="lead" style="max-width:200mm">这个作品的价值不只在「能用一个对话产品」，而在于它把几个原本分开的问题
      放进了同一个系统里：人格权威如何影响信任、人设保真与事实保真如何取舍、多智能体的分歧是真的还是演的。
      下面是四条可以被实验检验的命题。</p>

    <div class="props" style="margin-top:6mm">
      <div class="prop"><div class="no">01</div>
        <h4>「先贤光环」会放大 AI 过度依赖吗</h4>
        <p>同一个错误答案，由历史人物的口吻说出，是否比中性 AI 更容易被接受？
        被试内四条件：裸模型 / 中性 AI / 人物人设 / 人物人设 + 先贤反问。测错误采纳率与主动质疑率。</p></div>
      <div class="prop"><div class="no">02</div>
        <h4>人设保真 vs 事实保真，用户接受哪种妥协</h4>
        <p>当人设要求「像他那样说话」而事实要求「他没说过」，四种策略（硬拒绝 / 软转向 /
        以人物口吻承认不确定 / 脱离人设）里，用户最能接受哪一种。可用真实日志做内容分析。</p></div>
      <div class="prop"><div class="no">03</div>
        <h4>群贤论道里的分歧，是真的还是演的</h4>
        <p>多个先贤智能体对同一问题的立场多样性，会随轮次收敛到中庸共识，还是维持真实分歧？
        15 个问题 × 6 组人物 × 5 轮，用立场距离曲线检验，再测用户「获得新视角」的评分。</p></div>
      <div class="prop"><div class="no">04</div>
        <h4>谁有权让孔子说话</h4>
        <p>把历史文化人物做成可对话对象，伦理边界在哪里。西方已有 deadbots / griefbots 讨论，
        但「逝去的文明偶像」是另一套问题：涉及文化归属、集体记忆与教育责任。</p></div>
    </div>

    <div class="limits">
      <ul>
        <li>还没有对照组的用户研究。以上是设计假设与可执行的研究计划，不是结论。</li>
        <li>251 位人物的人格靠人工整理（公开资料 + 作品），仍是策展，不是完整的学术传记。</li>
        <li>让逝者说话本身有伦理风险。产品用「仅供娱乐」的免责与反幻觉护栏降低风险，但没有解决它。</li>
      </ul>
    </div>

    <div class="refs">
      <p>Shanahan, M. et al. Role play with large language models. <i>Nature</i> 623, 493–498 (2023).</p>
      <p>Buçinca, Z., Malaya, M. B., Gajos, K. Z. To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI. <i>CSCW</i> (2021).</p>
      <p>Du, Y. et al. Improving Factuality and Reasoning in Language Models through Multiagent Debate. <i>ICML</i> (2024).</p>
      <p>Nass, C., Moon, Y. Machines and Mindlessness: Social Responses to Computers. <i>Journal of Social Issues</i> 56(1) (2000).</p>
      <p>Weisz, J. D. et al. Design Principles for Generative AI Applications. <i>CHI</i> (2024).</p>
      <p>Hollanek, T., Nowaczyk-Basińska, K. Griefbots, Deadbots, Postmortem Avatars. <i>Philosophy &amp; Technology</i> (2024).</p>
    </div>

    <div class="closing">作品做到这里，问题才刚开始：<span>我们到底想让 AI 替我们回答，还是替我们追问。</span></div>
  </div>
  <div class="foot"><span>DEAR SOCRATES · ACADEMIC VALUE</span><span>08</span></div>
</section>
"""

html = HEAD + P1 + P2 + P3 + P4 + P5 + P6 + P7 + P8 + "\n</body>\n</html>\n"
open('/root/socrates-folio/index.html','w').write(html)
print("bytes", len(html))