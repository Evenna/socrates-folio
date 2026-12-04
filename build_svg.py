IA_SVG = r"""
<svg class="dgm" viewBox="0 0 1000 306" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#9A9388"/>
    </marker>
    <marker id="arg" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#C9A227"/>
    </marker>
  </defs>
  <g font-family="Inter, Noto Sans CJK SC" >
    <!-- lane labels -->
    <text x="30" y="16" font-size="10.5" letter-spacing="2.4" fill="#6A645B">① 私人路径 · PRIVATE</text>
    <text x="30" y="110" font-size="10.5" letter-spacing="2.4" fill="#6A645B">② 浏览发现 · BROWSE</text>
    <text x="30" y="204" font-size="10.5" letter-spacing="2.4" fill="#6A645B">③ 公共广场 · AGORA</text>

    <!-- lane 1 -->
    <g>
      <rect x="30" y="26" width="150" height="50" rx="3" fill="#14120F" stroke="#C9A227" stroke-opacity=".75"/>
      <text x="44" y="47" font-size="13" fill="#EDE8DF">Home · 提问</text>
      <text x="44" y="64" font-size="10.5" fill="#9A9388">一句话，先写你自己的问题</text>
      <line x1="180" y1="51" x2="204" y2="51" stroke="#9A9388" stroke-width="1" marker-end="url(#ar)"/>
      <rect x="208" y="26" width="146" height="50" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".22"/>
      <text x="222" y="47" font-size="13" fill="#EDE8DF">Recommend 荐师</text>
      <text x="222" y="64" font-size="10.5" fill="#9A9388">5 类意图 · 领域加权</text>
      <line x1="354" y1="51" x2="374" y2="51" stroke="#9A9388" stroke-width="1" marker-end="url(#ar)"/>
      <rect x="378" y="26" width="118" height="50" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".22"/>
      <text x="392" y="47" font-size="13" fill="#EDE8DF">Deck 牌阵</text>
      <text x="392" y="64" font-size="10.5" fill="#9A9388">只发四张牌</text>
      <path d="M496,41 C514,41 512,24 528,24" fill="none" stroke="#9A9388" stroke-width="1" marker-end="url(#ar)"/>
      <path d="M496,61 C514,61 512,80 528,80" fill="none" stroke="#9A9388" stroke-width="1" marker-end="url(#ar)"/>
      <rect x="532" y="2" width="152" height="46" rx="3" fill="#14120F" stroke="#C9A227" stroke-opacity=".75"/>
      <text x="546" y="22" font-size="13" fill="#EDE8DF">1 : 1 对话</text>
      <text x="546" y="39" font-size="10.5" fill="#9A9388">人格 Prompt + 检索</text>
      <rect x="532" y="58" width="152" height="46" rx="3" fill="#14120F" stroke="#C9A227" stroke-opacity=".75"/>
      <text x="546" y="78" font-size="13" fill="#EDE8DF">圆桌 · 4–6 人</text>
      <text x="546" y="95" font-size="10.5" fill="#9A9388">独立作答 + 主持综合</text>
    </g>

    <!-- lane 2 -->
    <g>
      <rect x="30" y="120" width="150" height="50" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".22"/>
      <text x="44" y="141" font-size="13" fill="#EDE8DF">Advisors 人物库</text>
      <text x="44" y="158" font-size="10.5" fill="#9A9388">251 位 · 18 个领域</text>
      <line x1="180" y1="145" x2="204" y2="145" stroke="#9A9388" stroke-width="1" marker-end="url(#ar)"/>
      <rect x="208" y="120" width="192" height="50" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".22"/>
      <text x="222" y="141" font-size="13" fill="#EDE8DF">人物页</text>
      <text x="222" y="158" font-size="10.5" fill="#9A9388">生平时间轴 · 名言 · 提问框</text>
      <path d="M400,138 C462,132 470,40 530,28" fill="none" stroke="#9A9388" stroke-width="1"
            stroke-dasharray="4 4" marker-end="url(#ar)"/>
      <text x="412" y="112" font-size="9.5" fill="#6A645B">选中即进入</text>
    </g>

    <!-- lane 3 -->
    <g>
      <rect x="30" y="214" width="110" height="50" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".22"/>
      <text x="44" y="235" font-size="13" fill="#EDE8DF">Themes</text>
      <text x="44" y="252" font-size="10.5" fill="#9A9388">按领域进入</text>
      <line x1="140" y1="239" x2="164" y2="239" stroke="#9A9388" stroke-width="1" marker-end="url(#ar)"/>
      <rect x="168" y="214" width="114" height="50" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".22"/>
      <text x="182" y="235" font-size="13" fill="#EDE8DF">Hall × 7</text>
      <text x="182" y="252" font-size="10.5" fill="#9A9388">哲学 · 科学 · 商业…</text>
      <line x1="282" y1="239" x2="306" y2="239" stroke="#9A9388" stroke-width="1" marker-end="url(#ar)"/>
      <rect x="310" y="214" width="120" height="50" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".22"/>
      <text x="324" y="235" font-size="13" fill="#EDE8DF">Debate 辩论</text>
      <text x="324" y="252" font-size="10.5" fill="#9A9388">正 / 反 / 未决</text>
      <line x1="430" y1="239" x2="454" y2="239" stroke="#9A9388" stroke-width="1" marker-end="url(#ar)"/>
      <rect x="458" y="214" width="106" height="50" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".22"/>
      <text x="472" y="235" font-size="13" fill="#EDE8DF">Verdict</text>
      <text x="472" y="252" font-size="10.5" fill="#9A9388">判词 · 可发布</text>
      <line x1="564" y1="239" x2="588" y2="239" stroke="#9A9388" stroke-width="1" marker-end="url(#ar)"/>
      <rect x="592" y="214" width="132" height="50" rx="3" fill="#14120F" stroke="#C9A227" stroke-opacity=".75"/>
      <text x="606" y="235" font-size="13" fill="#EDE8DF">Stories 故事</text>
      <text x="606" y="252" font-size="10.5" fill="#9A9388">公开档案 · 可追问</text>
    </g>

    <!-- loop back -->
    <path d="M724,264 V294 H9 V52 H26" fill="none" stroke="#C9A227" stroke-opacity=".65" stroke-width="1"
          stroke-dasharray="5 5" marker-end="url(#arg)"/>
    <text x="330" y="290" font-size="10" fill="#C9A227" letter-spacing="1.2">同一个问题，换一种问法：判词与故事回到首页</text>
  </g>
</svg>
"""

TECH_SVG = r"""
<svg class="dgm" viewBox="0 0 1000 208" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="ar2" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#9A9388"/>
    </marker>
  </defs>
  <g font-family="Inter, Noto Sans CJK SC">
    <rect x="0" y="6" width="268" height="160" rx="3" fill="none" stroke="#EDE8DF" stroke-opacity=".18" stroke-dasharray="4 4"/>
    <text x="10" y="24" font-size="9.5" letter-spacing="2" fill="#6A645B">CLOUDFLARE PAGES · 静态托管</text>
    <rect x="14" y="36" width="240" height="118" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".25"/>
    <text x="26" y="58" font-size="12.5" fill="#EDE8DF">单文件 SPA · index.html</text>
    <text x="26" y="80" font-size="10.5" fill="#9A9388">agora.js · story-community.js</text>
    <text x="26" y="100" font-size="10.5" fill="#9A9388">251 人物插画（WebP）· 无构建步骤</text>
    <text x="26" y="120" font-size="10.5" fill="#9A9388">?view= 路由 · 打印与移动端适配</text>

    <text x="286" y="86" font-size="9.5" fill="#6A645B">fetch /api/* · JSON</text>
    <line x1="272" y1="100" x2="312" y2="100" stroke="#9A9388" stroke-width="1" marker-end="url(#ar2)"/>

    <rect x="316" y="20" width="286" height="146" rx="3" fill="#14120F" stroke="#C9A227" stroke-opacity=".7"/>
    <text x="330" y="42" font-size="12.5" fill="#EDE8DF">CLOUDFLARE WORKER · socrates-api</text>
    <text x="330" y="64" font-size="10.5" fill="#9A9388">/api/people · /api/recommend</text>
    <text x="330" y="84" font-size="10.5" fill="#9A9388">/api/chat/respond · /api/chat/group/*</text>
    <text x="330" y="104" font-size="10.5" fill="#9A9388">/api/agora/halls · turn · round</text>
    <text x="330" y="124" font-size="10.5" fill="#9A9388">/api/agora/verdict · publish</text>
    <text x="330" y="150" font-size="10" fill="#C9A227">密钥只在服务端 · CORS 白名单</text>

    <text x="614" y="78" font-size="9.5" fill="#6A645B">人格 Prompt + 检索片段</text>
    <line x1="602" y1="92" x2="642" y2="92" stroke="#9A9388" stroke-width="1" marker-end="url(#ar2)"/>

    <rect x="646" y="20" width="176" height="68" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".25"/>
    <text x="660" y="44" font-size="12.5" fill="#EDE8DF">DeepSeek</text>
    <text x="660" y="64" font-size="10.5" fill="#9A9388">deepseek-flash · 流式返回</text>

    <line x1="602" y1="140" x2="642" y2="140" stroke="#9A9388" stroke-width="1" stroke-dasharray="4 4" marker-end="url(#ar2)"/>
    <text x="612" y="132" font-size="9.5" fill="#6A645B">读写</text>
    <rect x="646" y="106" width="176" height="60" rx="3" fill="#14120F" stroke="#EDE8DF" stroke-opacity=".25"/>
    <text x="660" y="128" font-size="12.5" fill="#EDE8DF">KV · AGORA_KV</text>
    <text x="660" y="148" font-size="10.5" fill="#9A9388">辩论 · 判词 · 已发布故事</text>

    <line x1="0" y1="180" x2="1000" y2="180" stroke="#EDE8DF" stroke-opacity=".1"/>
    <text x="0" y="199" font-size="9.8" fill="#6A645B">FastAPI + SQLAlchemy + SQLite —— 本地开发版，路由与 Worker 等价；数据源 people_dataset_v1.json（251 人 · 18 个领域）。</text>
  </g>
</svg>
"""

ELENCHUS_SVG = r"""
<svg class="dgm" viewBox="0 0 260 260" xmlns="http://www.w3.org/2000/svg" style="width:100%">
  <g font-family="Inter, Noto Sans CJK SC">
    <circle cx="130" cy="130" r="86" fill="none" stroke="#EDE8DF" stroke-opacity=".18" stroke-dasharray="3 5"/>
    <g fill="#EDE8DF" font-size="9.5" letter-spacing="1.6" text-anchor="middle">
      <circle cx="130" cy="44" r="3" fill="#C9A227"/>
      <text x="130" y="26" fill="#C9A227">01  接住</text>
      <text x="130" y="14" font-size="8.2" fill="#6A645B">HOLD</text>

      <circle cx="216" cy="130" r="3" fill="#C9A227"/>
      <text x="216" y="152" fill="#C9A227">02  重述</text>
      <text x="216" y="164" font-size="8.2" fill="#6A645B">REFRAME</text>

      <circle cx="130" cy="216" r="3" fill="#C9A227"/>
      <text x="130" y="238" fill="#C9A227">03  反问</text>
      <text x="130" y="250" font-size="8.2" fill="#6A645B">CHALLENGE</text>

      <circle cx="44" cy="130" r="3" fill="#C9A227"/>
      <text x="44" y="152" fill="#C9A227">04  归还</text>
      <text x="44" y="164" font-size="8.2" fill="#6A645B">RETURN</text>
    </g>
    <g fill="none" stroke="#EDE8DF" stroke-opacity=".3" stroke-width="1">
      <path d="M158,58 A86,86 0 0 1 202,102" marker-end="url(#ar)"/>
      <path d="M202,158 A86,86 0 0 1 158,202" marker-end="url(#ar)"/>
      <path d="M102,202 A86,86 0 0 1 58,158" marker-end="url(#ar)"/>
      <path d="M58,102 A86,86 0 0 1 102,58" marker-end="url(#ar)"/>
    </g>
    <text x="130" y="126" text-anchor="middle" font-family="EB Garamond, Noto Serif CJK SC" font-size="15" fill="#EDE8DF">elenchus</text>
    <text x="130" y="144" text-anchor="middle" font-size="8.5" letter-spacing="1.6" fill="#6A645B">一次回答的四步</text>
  </g>
</svg>
"""