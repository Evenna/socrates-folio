HEAD = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>Dear Socrates — 苏格拉底请回答 · 作品集</title>
<link rel="stylesheet" href="assets/fonts/fonts.css">
<style>
  @page { size: A4 landscape; margin: 0; }
  *{box-sizing:border-box;margin:0;padding:0}
  :root{
    --bg:#0B0A09; --ink:#EDE8DF; --mut:#9A9388; --dim:#6A645B;
    --line:rgba(237,232,223,.16); --line2:rgba(237,232,223,.08);
    --gold:#C9A227; --gold-l:#DDBB63; --gold-d:rgba(201,162,39,.45);
  }
  html,body{background:#151413;}
  body{font-family:"Inter","Noto Sans CJK SC",Arial,sans-serif;color:var(--ink);
       -webkit-font-smoothing:antialiased;font-weight:300;}
  .page{width:297mm;height:210mm;background:var(--bg);position:relative;overflow:hidden;
        margin:0 auto 6mm;page-break-after:always;break-after:page;}
  .page:last-child{page-break-after:auto}
  .pad{position:absolute;inset:12mm 15mm 9mm 15mm;display:flex;flex-direction:column;}
  /* header */
  .head{display:flex;align-items:flex-start;gap:3mm;margin-bottom:7mm}
  .head .bar{width:.7mm;height:13mm;background:var(--gold);margin-top:.6mm}
  .head h2{font-size:4.4mm;font-weight:500;letter-spacing:.05em;line-height:1.1}
  .head .en{font-size:2.1mm;letter-spacing:.24em;color:var(--dim);margin-top:2.4mm;text-transform:uppercase}
  .head .no{margin-left:auto;font-size:2.3mm;letter-spacing:.2em;color:var(--dim);padding-top:1mm;
            font-variant-numeric:tabular-nums}
  .foot{position:absolute;left:15mm;right:15mm;bottom:4.5mm;display:flex;justify-content:space-between;
        font-size:2mm;letter-spacing:.16em;color:#57524A;text-transform:uppercase}
  /* type */
  .k{font-size:2.1mm;letter-spacing:.2em;color:var(--dim);text-transform:uppercase}
  .t{font-size:3.4mm;font-weight:500;letter-spacing:.03em}
  p{font-size:2.75mm;line-height:1.85;color:#C8C2B8;font-weight:300}
  .sm{font-size:2.35mm;line-height:1.75;color:#958E83;font-weight:300}
  .lead{font-size:3.25mm;line-height:1.95;color:#DCD6CB;font-weight:300;letter-spacing:.01em}
  .lead em{font-style:normal;color:#fff;font-weight:500}
  .gold{color:var(--gold)}
  .serif{font-family:"EB Garamond","Noto Serif CJK SC",serif}
  .hr{height:.25mm;background:var(--line);width:100%}
  .num{font-variant-numeric:tabular-nums}
  /* cover */
  .cover-shot{position:absolute;top:0;right:0;width:55%;height:100%;overflow:hidden}
  .cover-shot img{width:100%;height:100%;object-fit:cover;object-position:50% 42%;
      filter:contrast(1.02) brightness(.92)}
  .cover-shot:after{content:"";position:absolute;inset:0;
      background:linear-gradient(90deg,var(--bg) 0%,var(--bg) 18%,rgba(11,10,9,.82) 32%,
                 rgba(11,10,9,.25) 55%,rgba(11,10,9,0) 72%);}
  .cover-left{position:absolute;left:15mm;top:12mm;width:43%;height:186mm;z-index:2;
      display:flex;flex-direction:column}
  .eyebrow{display:flex;align-items:center;gap:3mm;font-size:2.05mm;letter-spacing:.32em;color:var(--dim)}
  .eyebrow i{display:block;width:10mm;height:.25mm;background:var(--gold)}
  .logo{font-family:"EB Garamond","Noto Serif CJK SC",serif;font-size:17.5mm;font-weight:400;
        letter-spacing:.01em;line-height:1;margin-top:13mm}
  .logo span{display:block;font-size:8.4mm;color:var(--gold);letter-spacing:.16em;margin-top:2mm;
        font-family:"Noto Serif CJK SC",serif;font-weight:300}
  .tagline{font-size:2.7mm;line-height:1.85;color:#A9A296;margin-top:6mm;letter-spacing:.04em}
  .cover-mid{margin-top:auto;padding-top:5mm;border-top:.25mm solid var(--line)}
  .cover-mid .k{margin-bottom:2.6mm}
  .role{display:flex;gap:3mm;font-size:2.35mm;line-height:1.5;color:#BFB8AC;padding:1.5mm 0;
        border-bottom:.2mm solid var(--line2)}
  .role span{color:var(--dim);letter-spacing:.08em;width:11mm;flex:none}
  .cover-foot{position:absolute;left:15mm;bottom:9mm;font-size:2.25mm;line-height:1.95;color:#7C766C;
        letter-spacing:.04em}
  .cover-foot b{color:#CFC8BC;font-weight:500}
  /* generic layout */
  .two{display:grid;grid-template-columns:1fr 1fr;gap:9mm}
  .cols{display:grid;gap:8mm}
  .shot{position:relative;overflow:hidden;border:.25mm solid rgba(237,232,223,.13);
        border-radius:.7mm;background:#100F0E}
  .shot img{width:100%;height:100%;object-fit:cover;display:block}
  .cap{display:flex;gap:2.6mm;margin-top:1.8mm;font-size:2.3mm;line-height:1.55;color:#8F877B}
  .cap b{color:var(--ink);font-weight:500;flex:none}
  .cap i{font-style:normal;color:var(--gold);flex:none;letter-spacing:.08em;font-variant-numeric:tabular-nums}
  /* page 2 */
  .p2{display:grid;grid-template-columns:1.32fr .95fr;gap:10mm;flex:1}
  .sec{display:grid;grid-template-columns:6mm 1fr;gap:2.5mm;padding:3.4mm 0;border-top:.2mm solid var(--line2)}
  .sec:first-child{border-top:none;padding-top:0}
  .sec .n{font-size:2.2mm;color:var(--gold);letter-spacing:.1em;padding-top:.6mm}
  .sec h3{font-size:2.95mm;font-weight:500;margin-bottom:1.4mm;letter-spacing:.03em}
  .sec p{font-size:2.6mm;line-height:1.8}
  .lit{border-top:.25mm solid var(--line);padding:3mm 0;display:flex;flex-direction:column;gap:1.2mm}
  .lit .src{font-size:1.95mm;letter-spacing:.12em;color:var(--dim);text-transform:uppercase}
  .lit .say{font-family:"EB Garamond","Noto Serif CJK SC",serif;font-size:2.95mm;line-height:1.5;color:#E2DCD0}
  .lit .use{font-size:2.3mm;line-height:1.65;color:#918A7E}
  .lit .use b{color:var(--gold);font-weight:500;letter-spacing:.08em;font-size:2mm}
  .stat{display:flex;gap:7mm;margin-top:4mm;padding-top:3.2mm;border-top:.25mm solid var(--line)}
  .stat div b{display:block;font-family:"EB Garamond",serif;font-size:6.2mm;font-weight:500;
        letter-spacing:.01em;color:#EFE9DD;line-height:1;font-variant-numeric:tabular-nums}
  .stat div span{display:block;margin-top:1.2mm;font-size:1.95mm;letter-spacing:.14em;color:var(--dim)}
  .rq{margin-top:4mm;padding:3.4mm 4mm;border-left:.7mm solid var(--gold);
      font-family:"EB Garamond","Noto Serif CJK SC",serif;font-size:3.1mm;line-height:1.65;color:#E6DFD1}
  .rq b{display:block;font-family:"Inter","Noto Sans CJK SC";font-size:1.95mm;letter-spacing:.2em;
      color:var(--gold);font-weight:500;margin-bottom:1.6mm;text-transform:uppercase}
  /* page 3 */
  .dgm{width:100%;display:block}
  .dgm-cap{display:flex;gap:3mm;margin:1.6mm 0 5mm;font-size:2.3mm;line-height:1.7;color:#8F877B}
  .dgm-cap b{color:var(--ink);font-weight:500;flex:none;letter-spacing:.06em}
  .princ{display:grid;grid-template-columns:repeat(3,1fr);gap:7mm;margin-top:3mm;padding-top:3.4mm;
      border-top:.25mm solid var(--line)}
  .princ h4{font-size:2.7mm;font-weight:500;margin-bottom:1.2mm}
  .princ h4 i{font-style:normal;color:var(--gold);font-size:2mm;letter-spacing:.1em;margin-right:1.6mm}
  .princ p{font-size:2.3mm;line-height:1.7;color:#8F877B}
  /* page 7 */
  .ds{display:grid;grid-template-columns:1.05fr .95fr;gap:10mm;flex:1}
  .chip{height:7mm;border-radius:.6mm;border:.2mm solid var(--line)}
  .swatches{display:grid;grid-template-columns:repeat(4,1fr);gap:2.5mm;margin:1.8mm 0 4mm}
  .swatches div span{display:block;font-size:1.9mm;color:var(--dim);letter-spacing:.08em;margin-top:1mm;
      font-variant-numeric:tabular-nums}
  .typerow{display:flex;align-items:baseline;gap:4mm;padding:2.2mm 0;border-bottom:.2mm solid var(--line2)}
  .typerow .lab{font-size:1.9mm;color:var(--dim);letter-spacing:.14em;width:16mm;flex:none}
  .typerow .spec{font-size:2.2mm;color:#8F877B;margin-left:auto;font-variant-numeric:tabular-nums}
  .spec-list{display:flex;flex-direction:column;gap:2.2mm;margin-top:2mm}
  .spec-list div{display:grid;grid-template-columns:20mm 1fr;gap:3mm;font-size:2.35mm;line-height:1.6;color:#A69E92}
  .spec-list b{color:var(--ink);font-weight:500}
  /* page 8 */
  .props{display:grid;grid-template-columns:1fr 1fr;gap:6mm 8mm}
  .prop{padding-top:2.6mm;border-top:.25mm solid var(--line)}
  .prop .no{font-family:"EB Garamond",serif;font-size:3mm;color:var(--gold);letter-spacing:.1em}
  .prop h4{font-size:2.75mm;font-weight:500;margin:1mm 0 1.4mm;line-height:1.4}
  .prop p{font-size:2.3mm;line-height:1.7;color:#8F877B}
  .limits{margin-top:4mm;padding-top:3mm;border-top:.25mm solid var(--line)}
  .limits li{list-style:none;font-size:2.3mm;line-height:1.7;color:#8F877B;padding-left:4mm;position:relative;
      margin-bottom:1.4mm}
  .limits li:before{content:"—";position:absolute;left:0;color:var(--gold)}
  .refs{columns:2;column-gap:8mm;margin-top:3mm}
  .refs p{font-size:1.95mm;line-height:1.6;color:#6F6A60;margin-bottom:1.4mm;break-inside:avoid}
  .closing{font-family:"EB Garamond","Noto Serif CJK SC",serif;font-size:3.6mm;line-height:1.6;
      color:#E8E1D2;margin-top:4mm;padding-top:3.4mm;border-top:.25mm solid var(--line)}
  .closing span{color:var(--gold)}
</style>
</head>
<body>
"""