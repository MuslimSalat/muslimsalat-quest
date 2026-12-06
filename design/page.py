"""The page around the boards: recommendation, platform limits, feature list, decisions, and all CSS."""

APP_CSS = r"""
.app{--bg:#10172E;--card:#1A2341;--card2:#222C4F;--line:#2E395F;--ink:#F3F1EA;--muted:#AEB6C8;--dim:#7F89A8;--gold:#E8B83A;--goldt:#E8B83A;--goldsoft:#322B14;--goldline:#6B5520;--ok:#9BD3AA;--warnbg:#3A2C0E;--warn:#FFDB8A;--on:#1A1400;
 background:var(--bg);color:var(--ink);border-radius:24px;overflow:hidden;box-sizing:border-box;font:15px/1.35 Inter,system-ui,sans-serif;position:relative;display:flex;text-align:left}
.app.light{--bg:#FBFAF6;--card:#FFFFFF;--card2:#F4F1E9;--line:#E7E2D6;--ink:#1F1D18;--muted:#5E5A50;--dim:#8A867A;--gold:#B8860B;--goldt:#7A5A0C;--goldsoft:#FBF3DE;--goldline:#E4C56E;--ok:#1E5A2B;--warnbg:#FBF0D2;--warn:#6A4C05;--on:#1A1400}
.app *{box-sizing:border-box}
.app h3,.app h4,.app p{margin:0}
.ic{flex:none}
.ib{width:48px;height:48px;display:inline-flex;align-items:center;justify-content:center;border-radius:24px;color:var(--muted)}
.tools{display:flex;gap:2px}
.lab{color:var(--muted);font-weight:600;letter-spacing:.02em}
.pname{font:600 40px/1.1 Fraunces,Georgia,serif}
.count{display:flex;align-items:baseline;gap:2px;font-family:Fraunces,Georgia,serif;font-variant-numeric:tabular-nums lining-nums;color:var(--goldt)}
.count b{font-weight:600;line-height:.98;letter-spacing:-.02em}
.count i{font-style:normal;font-weight:600;opacity:.75}
.ram{display:flex;align-items:center;gap:8px;align-self:center;background:var(--goldsoft);border:1px solid var(--goldline);color:var(--goldt);border-radius:999px;padding:3px 14px;font-weight:600}
.row{display:grid;grid-template-columns:1fr auto 70px;align-items:center;gap:10px;border-radius:12px}
.row .tm{text-align:right;font-variant-numeric:tabular-nums;font-weight:600}
.row .am{color:var(--dim);display:flex}
.row.past{color:var(--dim)}
.row.past .tm{font-weight:400}
.row.now{color:var(--goldt);background:var(--goldsoft)}
.row.now .am{color:var(--goldt)}
.row.next{box-shadow:inset 0 0 0 2px var(--goldline);background:var(--card)}
.row.k-rise,.row.k-suhoor,.row.k-imsak{font-size:.9em}
.row.k-rise .nm,.row.k-suhoor .nm,.row.k-imsak .nm{color:var(--muted)}
.row.past.k-rise .nm{color:var(--dim)}
/* compact clock */
.clock.compact{flex-direction:column;padding:6px 14px 10px}
.compact .chead{display:flex;align-items:center;justify-content:space-between;height:48px;flex:none}
.compact .place{font-weight:600;font-size:15px;padding-left:4px}
.compact .hero{flex:1;min-height:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}
.compact .count b{font-size:88px}
.compact .count i{font-size:30px}
.compact.many .count b{font-size:68px}
.compact.many .count i{font-size:24px}
.compact.tight .count b{font-size:72px}
.compact .sub{font-size:16px;color:var(--ink);text-align:center}
.compact .ram{font-size:13px;margin-bottom:0}
.compact .rows{display:flex;flex-direction:column;gap:1px}
.compact .row{height:36px;padding:0 10px;font-size:17px}
.compact.many .row{height:30px;font-size:15px}
.compact .foot{font-size:11.5px;color:var(--muted);text-align:center;padding-top:8px;line-height:1.3}
.ban{display:flex;align-items:center;gap:10px;border-radius:14px;padding:8px 10px;margin:2px 0;flex:none;border:1px solid var(--line);background:var(--card)}
.ban .bt{flex:1;min-width:0;display:flex;flex-direction:column}
.ban b{font-size:13.5px}.ban small{font-size:11.5px;color:var(--muted);line-height:1.3}
.ban.gold{background:var(--goldsoft);border-color:var(--goldline);color:var(--goldt)}
.ban.warn{background:var(--warnbg);border-color:var(--goldline);color:var(--warn)}
.ban .act{border:1px solid currentColor;border-radius:999px;padding:6px 10px;font-weight:600;font-size:12px;white-space:nowrap}
.ban .x{display:flex;opacity:.8}
/* large clock */
.clock.large{padding:0}
.large .lleft{width:590px;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:40px 24px 70px;position:relative;text-align:center}
.large .lleft .ram{position:absolute;top:34px;left:50%;transform:translateX(-50%);font-size:20px;white-space:nowrap}
.large .lab{font-size:22px}
.large .pname{font-size:60px;margin:2px 0}
.large .count b{font-size:184px}
.large .count i{font-size:62px}
.large .sub{font-size:24px;max-width:520px}
.large .times{position:absolute;bottom:26px;left:28px;right:18px;display:flex;gap:8px;justify-content:center;align-items:center;color:var(--muted);font-size:16px}
.large .lright{flex:1;background:var(--card);border-left:1px solid var(--line);display:flex;flex-direction:column;padding:20px 22px}
.large .chead{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:12px}
.large .date{display:flex;flex-direction:column;padding-left:12px}
.large .date b{font-size:20px}.large .date small{font-size:14px;color:var(--muted)}
.large .rows{flex:1;display:flex;flex-direction:column;justify-content:center;gap:6px}
.large .row{height:66px;padding:0 16px;font-size:28px;grid-template-columns:1fr auto 92px}
.large.many .row{height:60px;font-size:24px}
.large .row.next{background:var(--card2)}
.large .awake{display:flex;gap:8px;align-items:center;justify-content:center;color:var(--muted);font-size:14px;margin-top:10px}
.large .ban{margin-bottom:8px}
/* screens */
.scr{flex-direction:column}
.shead{display:flex;align-items:center;gap:4px;padding:8px 12px 0;min-height:60px}
.shead h4{font:600 22px/1.2 Fraunces,Georgia,serif;padding-left:6px}
.sbody{flex:1;min-height:0;display:flex;flex-direction:column;gap:10px;padding:8px 16px;overflow:hidden}
.sfoot{display:flex;flex-direction:column;gap:8px;padding:8px 16px 16px;align-items:stretch}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;flex:none}
.it{display:flex;align-items:center;gap:12px;min-height:52px;padding:8px 14px;border-top:1px solid var(--line)}
.it:first-child{border-top:0}
.it .il{flex:1;min-width:0;display:flex;flex-direction:column}
.it b{font-weight:600}.it small{color:var(--muted);font-size:12.5px;line-height:1.3}
.it .val{color:var(--muted);font-size:14px;white-space:nowrap}
.it>.ic{color:var(--goldt)}
.it>.ic:last-child{color:var(--dim)}
.it.sel{background:var(--goldsoft)}
.it.col{flex-direction:column;align-items:stretch;gap:10px;padding:12px 14px}
.radio{width:20px;height:20px;border-radius:50%;border:2px solid var(--dim);flex:none}
.radio.on{border:6px solid var(--gold)}
.sw{width:46px;height:28px;border-radius:14px;background:var(--line);position:relative;flex:none}
.sw:after{content:"";position:absolute;width:22px;height:22px;top:3px;left:3px;border-radius:50%;background:#fff}
.sw.on{background:var(--gold)}.sw.on:after{left:21px}
.slider{height:6px;border-radius:3px;background:var(--line);position:relative;margin:4px 0 8px}
.slider i{display:block;height:6px;border-radius:3px;background:var(--gold);position:relative}
.slider i:after{content:"";position:absolute;right:-10px;top:-7px;width:20px;height:20px;border-radius:50%;background:#fff;box-shadow:0 1px 4px #0006}
.grp{font-size:13px;font-weight:600;color:var(--muted);padding:4px 4px 0}
.note{display:flex;gap:10px;align-items:flex-start;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:11px 13px;font-size:13.5px;color:var(--muted);flex:none}
.note>.ic{color:var(--goldt);margin-top:1px}
.small{font-size:12.5px;color:var(--muted);padding:0 4px}
.lead{font-size:16px}
.b{display:flex;align-items:center;justify-content:center;gap:10px;min-height:52px;border-radius:26px;font-weight:600;font-size:16px;flex:none}
.b.primary{background:var(--gold);color:var(--on)}
.b.secondary{border:1.5px solid var(--goldline);color:var(--goldt)}
.b.text{color:var(--muted);min-height:44px}
.seg{display:flex;background:var(--card);border:1px solid var(--line);border-radius:26px;padding:4px;gap:2px;flex:none}
.seg span{flex:1;text-align:center;padding:11px 2px;border-radius:22px;font-weight:600;font-size:14px;color:var(--muted)}
.seg span.on{background:var(--gold);color:var(--on)}
.field{display:flex;align-items:center;gap:10px;height:52px;border-radius:26px;background:var(--card);border:1.5px solid var(--goldline);padding:0 18px;color:var(--muted);flex:none}
.preview{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px;flex:none}
.preview small{color:var(--muted)}
.preview div{display:flex;justify-content:space-between;margin-top:10px}
.preview span{display:flex;flex-direction:column;align-items:center;font-size:12px;color:var(--muted)}
.preview b{font-size:16px;color:var(--ink)}
.welcome{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:16px;padding:0 10px}
.welcome h3{font:600 28px/1.2 Fraunces,Georgia,serif;text-wrap:balance}
.welcome p{color:var(--muted)}
.welcome>.ic{color:var(--goldt)}
.appicon{width:132px;height:132px;border-radius:30px;display:block;background:var(--img-icon) center/cover}
.dots3{display:flex;gap:8px;justify-content:center;padding-top:4px}
.dots3 i{width:8px;height:8px;border-radius:4px;background:var(--line)}
.dots3 i.on{width:24px;background:var(--gold)}
.sum{display:flex;flex-direction:column;align-items:center;padding:6px 0 10px}
.sum span{color:var(--muted);font-weight:600}
.sum b{font:600 76px/1 Fraunces,Georgia,serif;color:var(--goldt)}
.dim{flex:1;display:flex;align-items:center;justify-content:center}
.sysdlg{background:#272A2F;color:#fff;border-radius:22px;padding:22px;display:flex;flex-direction:column;gap:10px;text-align:center;font-family:system-ui,sans-serif}
.sysdlg b{font-weight:600;margin-bottom:6px}
.sysdlg span{background:#3A3E45;border-radius:22px;padding:11px}
/* steps */
.step{flex-direction:column}
.stepart{height:270px;background:linear-gradient(#CFC8BB,#B4AC9E);position:relative}
.steptext{padding:18px 22px;display:flex;flex-direction:column;gap:6px}
.steptext .n{font:600 15px Inter,sans-serif;color:var(--goldt)}
.steptext b{font:600 22px/1.25 Fraunces,Georgia,serif}
.steptext p{color:var(--muted)}
.mini{position:absolute;left:140px;top:44px;width:120px;height:170px;background:#10172E;border-radius:12px;box-shadow:0 12px 26px #0005;display:flex;flex-direction:column;align-items:center;gap:9px;padding-top:26px}
.mini b{width:86px;height:86px;border-radius:50%;background:var(--img-body) center/115% 115%;margin-bottom:6px}
.mini i{width:84px;height:9px;border-radius:5px;background:#2E395F}
.mini.big{left:150px;top:96px;width:220px;height:136px;padding-top:18px}
.mini.big i{width:150px}
.mini.big b{width:76px;height:76px;margin-bottom:0}
.grabdemo{position:absolute;left:140px;top:222px;width:120px;display:flex;justify-content:center}
.handic{position:absolute;left:216px;top:216px;color:#1F1D18}
.s2 .wallline{position:absolute;inset:0 0 0 62%;background:#A79E8F;border-left:4px solid #EEEAE2}
.s2 .mini{left:112px;transform:perspective(500px) rotateY(-18deg)}
.s2 .snap{position:absolute;left:278px;top:52px;width:74px;height:158px;border:3px dashed #E8B83A;border-radius:12px;transform:perspective(500px) rotateY(-38deg)}
.s3 .mini{left:44px;top:30px}
.s3 .mini.big{left:150px;top:100px}
.s3 .corner{position:absolute;left:352px;top:214px;width:34px;height:34px;border-right:6px solid #1F1D18;border-bottom:6px solid #1F1D18;border-radius:0 0 18px 0}
/* adhan */
.adhan{background:radial-gradient(circle at 50% 44%,#25306A,#10172E 70%)}
.adh{flex:1;display:flex;flex-direction:column;align-items:center;padding:20px 22px 10px;text-align:center}
.adh .sub{color:var(--muted)}
.adhastro{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}
.arabic{font-family:Amiri,serif;direction:rtl}
.ptimes{width:100%;display:flex;justify-content:space-between;font-size:12px;color:var(--muted);margin:4px 0 8px;font-variant-numeric:tabular-nums}
.stopb{width:100%;min-height:64px;border-radius:32px;font-size:20px}
.hint{color:var(--muted);padding-top:6px;font-size:12px}
.adhl{flex:1;display:flex}
.adhl .lart{width:590px;flex:none;display:flex;flex-direction:column;justify-content:center}
.adhl .lside{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:6px;padding:0 40px 0 0}
.adhl .ram{font-size:16px;margin-bottom:26px}
.adhl .lab{font-size:20px}.adhl .pname.xl{font-size:48px}
.adhl .sub{font-size:20px;color:var(--muted);margin-bottom:30px}
.adhl .ptimes{font-size:15px}
.adhl .stopb{min-height:96px;border-radius:48px;font-size:30px;margin-top:10px}
.adhl .hint{font-size:16px}
/* system surfaces */
.toast,.media{width:440px;display:flex;align-items:center;gap:14px;background:rgba(34,36,40,.95);color:#fff;border-radius:22px;padding:14px 16px;font:14px/1.35 system-ui,sans-serif;box-shadow:0 14px 34px #0007;text-align:left}
.ti{width:46px;height:46px;border-radius:12px;background:var(--img-icon) center/cover;flex:none}
.tx{flex:1;display:flex;flex-direction:column;min-width:0}
.tx small{color:#A9ADB5;font-size:11.5px}.tx b{font-size:16px}.tx span{color:#D4D7DC}
.tb,.mbtn{background:#fff;color:#111;border-radius:999px;padding:9px 16px;font-weight:600;display:flex}
.mbtn{padding:11px}
.otherapp{width:620px;height:362px;background:#15171B;border-radius:22px;overflow:hidden;box-shadow:0 20px 50px #0006}
.vid{height:318px;background:linear-gradient(135deg,#3E5B6B,#1F2A33);display:flex;align-items:center;justify-content:center;color:#ffffffaa;font-size:60px}
.vbar{padding:19px 24px}.vbar i{display:block;height:6px;border-radius:3px;background:linear-gradient(90deg,#fff 38%,#555 38%)}
.bare{background:#6D685F;padding:16px;border-radius:24px}
.stack{display:flex;flex-direction:column;gap:12px;align-items:center;width:100%}
.bare .toast{width:100%}
/* astrolabe face */
.astro{position:relative;flex:none;margin-left:auto;margin-right:auto}
.astro>svg{position:absolute;inset:0;display:block;overflow:visible}
.a-throne,.a-rete{position:absolute;background:center/100% 100% no-repeat}
.a-throne{background-image:var(--img-throne)}
.a-rete{background-image:var(--img-rete);opacity:.74;filter:saturate(1.15) drop-shadow(0 2px 3px rgba(0,0,0,.6))}
.sounding .a-rete{opacity:.85}
.a-veil{position:absolute;border-radius:50%;background:radial-gradient(closest-side,rgba(11,17,46,.97) 58%,rgba(11,17,46,.82) 72%,transparent 96%)}
.a-over{position:absolute;inset:0}.a-over svg{display:block;overflow:visible}
.a-core{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#F6EFDD;text-shadow:0 2px 10px #000b}
.a-lab{color:#F2D58C;font-weight:600;letter-spacing:.1em;text-transform:uppercase}
.a-big{font-family:Fraunces,Georgia,serif;font-weight:600;color:#FFE19A;line-height:1;font-variant-numeric:tabular-nums lining-nums;letter-spacing:-.02em}
.a-sec{font-family:Fraunces,Georgia,serif;font-weight:600;color:#E8B83A;line-height:1.15}
.a-sub{color:#DDE2F3;max-width:50%;line-height:1.25}
.a-core .arabic{color:#FFE19A;max-width:56%;line-height:1.5;text-align:center}
.clock.alarge{padding:0;background:radial-gradient(circle at 29% 52%,#232F69,#10172E 58%,#0B1024)}
.alarge .aleft{width:586px;flex:none;position:relative;display:flex;flex-direction:column;justify-content:center;background:repeating-radial-gradient(circle at 50% 54%,transparent 0 45px,rgba(232,184,58,.055) 45px 46px)}
.alarge .aleft .ram{position:absolute;left:14px;top:14px;font-size:13px;padding:3px 11px;z-index:2}
.alarge .aright{flex:1;min-width:0;display:flex;flex-direction:column;padding:14px 16px 14px;background:var(--card);border-left:1px solid var(--goldline)}
.alarge .chead{display:flex;justify-content:space-between;align-items:flex-start;gap:6px}
.alarge .date{display:flex;flex-direction:column;padding:6px 0 0 10px}
.alarge .date b{font:600 21px/1.25 Fraunces,Georgia,serif}.alarge .date small{font-size:13px;color:var(--muted)}
.alarge .date .arabic{font-size:17px;color:var(--goldt);text-align:left;direction:rtl;align-self:flex-start}
.arows{flex:1;display:flex;flex-direction:column;justify-content:center;gap:4px}
.arows .r{display:grid;grid-template-columns:14px 1fr auto 18px 76px;align-items:center;gap:9px;height:62px;padding:0 12px;border-radius:31px;font-size:22px;border:1px solid transparent}
.alarge.many .arows .r{height:55px;font-size:18px}
.arows .r i,.agrid .c i{width:11px;height:11px;border-radius:50%;background:#FFF4D6;box-shadow:0 0 0 2px var(--goldline)}
.arows .r .arabic{font-size:19px;color:var(--muted)}
.arows .r .am{color:var(--dim);display:flex}
.arows .r b{text-align:right;font-variant-numeric:tabular-nums;font-weight:600;font-size:23px}
.arows .r.past,.agrid .c.past{color:var(--dim)}
.arows .r.past b,.agrid .c.past b{font-weight:400}
.arows .r.past i,.agrid .c.past i{background:var(--dim);box-shadow:none}
.arows .r.past .arabic{color:var(--dim)}
.arows .r.now,.agrid .c.now{background:var(--goldsoft);color:var(--goldt);border-color:var(--goldline)}
.arows .r.now .arabic,.arows .r.now .am{color:var(--goldt)}
.arows .r.next,.agrid .c.next{box-shadow:inset 0 0 0 2px var(--gold);background:var(--card2)}
.arows .r.next i,.agrid .c.next i{background:var(--gold);box-shadow:0 0 0 3px var(--card2),0 0 0 5px var(--gold)}
.arows .r.k-rise,.arows .r.k-suhoor,.arows .r.k-imsak{font-size:18px}
.alarge.many .arows .r.k-rise,.alarge.many .arows .r.k-suhoor,.alarge.many .arows .r.k-imsak{font-size:15.5px}
.alarge.many .arows .r b{font-size:20px}.alarge.many .arows .r .arabic{font-size:16px}
.app.light .arows .r i,.app.light .agrid .c i{background:var(--gold)}
.app.light .arows .r.past i,.app.light .agrid .c.past i{background:var(--dim)}
.afoot{display:flex;flex-direction:column;gap:4px;font-size:12px;color:var(--muted);padding-left:8px}
.afoot span{display:flex;gap:7px;align-items:center}
.alarge .ban{margin:6px 0 0}
.clock.acompact{flex-direction:column;padding:4px 10px 8px;background:radial-gradient(circle at 50% 38%,#232F69,#10172E 70%)}
.app.light.clock.acompact{background:radial-gradient(circle at 50% 38%,#FFF3D2,#FBFAF6 70%)}
.acompact .chead{display:flex;align-items:center;justify-content:space-between;height:44px;flex:none}
.acompact .place{font-weight:600;font-size:15px;padding-left:6px;display:flex;flex-direction:column;line-height:1.2}
.acompact .place small{font-size:11px;color:var(--goldt)}
.agrid{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;column-gap:7px;row-gap:3px;align-content:center;padding-top:6px}
.agrid .c{display:grid;grid-template-columns:8px 1fr auto;gap:8px;align-items:center;height:28px;padding:0 10px;border-radius:14px;font-size:13.5px;border:1px solid transparent;white-space:nowrap}
.agrid .c i{width:7px;height:7px;box-shadow:none}
.agrid .c b{font-variant-numeric:tabular-nums;font-weight:600}
.acompact.many .agrid .c{height:25px;font-size:12.5px}
.acompact .foot{font-size:11px;color:var(--muted);text-align:center;line-height:1.3;padding-top:5px}
/* see-through Qibla */
.scene.mr{color:#fff;font-family:Inter,system-ui,sans-serif;text-align:center}
.mr .roomsvg{display:block}
.floorwrap{position:absolute;left:250px;top:196px;width:780px;height:780px;perspective:1100px}
.floorin{width:780px;height:780px;transform:rotateX(72deg)}
.floorin svg{display:block;overflow:visible;filter:drop-shadow(0 0 7px rgba(255,196,64,.75))}
.sightwrap{position:absolute;left:470px;top:44px;width:340px;height:340px;filter:drop-shadow(0 6px 16px rgba(0,0,0,.45))}
.sightwrap.big{left:425px;top:47px;width:430px;height:430px}
.mr .cue.right{top:494px}
.sightbox{display:block;position:relative;line-height:0}
.sightbox>i{position:absolute;background:center/100% 100% no-repeat}
.s-rete{background-image:var(--img-rete)!important;opacity:.62}
.s-throne{background-image:var(--img-throne)!important}
.sight{position:relative}
.beam{position:absolute;left:0;top:0;filter:blur(.6px)}
.sight{display:block;overflow:visible}
.mk{position:absolute;overflow:visible;filter:drop-shadow(0 4px 12px rgba(0,0,0,.35))}
.cue{position:absolute;left:50%;transform:translateX(-50%);top:398px;min-width:270px;border-radius:30px;padding:8px 30px 11px;background:rgba(11,16,34,.78);border:2px solid #FF5F52;white-space:nowrap}
.cue b{display:block;font:600 40px/1.15 Fraunces,Georgia,serif}.cue span{font-size:20px;color:#FFD2CD}
.cue.right{border-color:#58D68D}.cue.right b{color:#FFE08A}.cue.right span{color:#C9F4D9}
.cue.none{border-color:#C9CED8}.cue.none b{font-size:30px}.cue.none span{color:#DADDE5;font-size:17px}
.edge{position:absolute;top:150px;width:150px;display:flex;flex-direction:column;align-items:center;gap:2px;padding:26px 0;font-weight:600;font-size:21px;text-shadow:0 2px 8px #000}
.edge.right{right:0;background:linear-gradient(90deg,transparent,rgba(120,16,10,.7))}
.edge.left{left:0;background:linear-gradient(270deg,transparent,rgba(120,16,10,.7))}
.mrfoot{position:absolute;left:26px;bottom:20px;background:rgba(11,16,34,.74);border-radius:999px;padding:9px 18px;font-size:17px}
.mrbtn{position:absolute;right:26px;bottom:20px;background:rgba(11,16,34,.8);border:1.5px solid #F2C44C;color:#FFE08A;border-radius:999px;padding:10px 30px;font-weight:600;font-size:18px}
.mrcta{position:absolute;left:50%;transform:translateX(-50%);top:520px;background:#E8B83A;color:#1A1400;border-radius:999px;padding:14px 52px;font-weight:600;font-size:20px}
.scene.card_ .roomsvg{position:absolute;left:-320px;top:-80px}
.glass{--card:rgba(255,255,255,.06);--line:rgba(242,196,76,.45);--muted:#AEB6C8;--gold:#E8B83A;--on:#1A1400;position:absolute;left:46px;right:46px;top:20px;bottom:20px;border-radius:30px;background:rgba(13,19,44,.78);border:1.5px solid rgba(242,196,76,.7);box-shadow:0 20px 50px rgba(0,0,0,.4);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:16px 28px;font:15px/1.4 Inter,system-ui,sans-serif;color:#F3F1EA}
.glass h3{font:600 27px/1.2 Fraunces,Georgia,serif;margin:0}.glass p{margin:0;color:#C9CEE0}
.glass .ic{color:#F2C44C}
.glass .seg{align-self:stretch}
.way{display:flex;gap:14px;align-items:center;align-self:stretch;text-align:left;border:1px solid rgba(242,196,76,.42);border-radius:18px;padding:12px 16px;background:rgba(255,255,255,.05)}
.way>span{flex:1}.way b{display:block;font-size:16.5px}.way small{color:#AEB6C8;font-size:13.5px}
.way em{font-style:normal;font-size:11.5px;color:#1A1400;background:#E8B83A;border-radius:999px;padding:1px 8px;margin-left:8px;white-space:nowrap}
.gbtn{display:block;min-width:270px;background:#E8B83A;color:#1A1400;border-radius:999px;padding:12px 30px;font-weight:600;font-size:17px}
.gbtn.text{background:none;color:#AEB6C8;padding:0;font-size:15px}
.gsight{position:relative;line-height:0;flex:none}
.gsun{position:absolute;left:50%;top:50%;width:40px;height:40px;margin:-20px;border-radius:50%;background:radial-gradient(#fff7d6,#ffcf4a 55%,#e69a12);box-shadow:0 0 30px 10px rgba(255,205,80,.55)}
.gnorth{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font:600 46px Fraunces,Georgia,serif;font-style:normal;color:#FFE08A}
.glass .gwarn{border:1px solid #FF9B91;color:#FFD2CD;border-radius:14px;padding:7px 12px;font-size:13px}
.glass .glab{font-size:13px;margin-bottom:-4px}
/* Qibla in the window */
.qwrap{display:flex;justify-content:center;flex:none;padding-top:4px}
.qglow{border-radius:50%;box-shadow:0 0 30px rgba(232,184,58,.32);margin-top:10px}
.dial{position:relative}
.dial i{position:absolute;inset:0;background:center/100% 100% no-repeat}
.q-body{background-image:var(--img-body)!important}.q-rete{background-image:var(--img-rete)!important}.q-kaaba{background-image:var(--img-kaaba)!important}.q-needle{background-image:var(--img-needle)!important}.q-hub{background-image:var(--img-hub)!important}
.qhead{display:flex;flex-direction:column;align-items:center}
.qhead b{font:600 44px/1.1 Fraunces,Georgia,serif;color:var(--goldt)}
.qhead span{color:var(--muted)}
/* about, support, faces */
.aboutmark{display:flex;flex-direction:column;align-items:center;gap:6px;padding:6px 0 4px}
.aboutmark .appicon{width:96px;height:96px;border-radius:22px}.aboutmark span{color:var(--muted)}
.support{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;text-align:center;padding:0 6px}
.support h3{font:600 28px/1.2 Fraunces,Georgia,serif}.support p{color:var(--muted)}
.support .fine{font-size:12.5px}
.bigheart{color:var(--gold);line-height:0}.bigheart .ic{fill:currentColor}
.tips{display:grid;grid-template-columns:1fr 1fr;gap:10px;align-self:stretch;padding:4px 0}
.tip{min-height:56px;border-radius:28px;background:var(--gold);color:var(--on);display:flex;align-items:center;justify-content:center;font-weight:600;font-size:18px}
.tip.off{background:var(--card);color:var(--dim);border:1px solid var(--line)}
.tip.busy{background:var(--goldsoft);color:var(--goldt);border:1px solid var(--goldline)}
.faces{display:flex;gap:12px;flex:none}
.face{flex:1;border:1.5px solid var(--line);border-radius:16px;padding:8px;display:flex;flex-direction:column;align-items:center;gap:5px}
.face.on{border:2px solid var(--gold);background:var(--goldsoft)}
.fthumb{width:102px;height:160px;overflow:hidden;border-radius:9px}
.fthumb>div{width:320px;height:500px;transform:scale(.32);transform-origin:0 0}
/* scenes */
.scene{width:1280px;height:720px;position:relative;overflow:hidden;border-radius:22px}
.scene>svg{display:block}
.win{position:absolute}
.winin{border-radius:18px;overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.45),0 0 0 1px #ffffff22}
.winbar{height:26px;margin:10px auto 0;border-radius:13px;background:rgba(30,32,36,.82);display:flex;align-items:center;justify-content:space-between;padding:0 12px}
.winbar .grab{width:44%;height:5px;border-radius:3px;background:#fff}
.winbar .dots,.winbar .x{width:8px;height:8px;border-radius:4px;background:#aaa}
"""

PAGE_CSS = r"""
/* tokens: page paper, ink, muted, line, accent. Display Fraunces, body Inter. One column: verdict, limits, boards, features, questions. */
:root{--p-bg:#FBFAF6;--p-card:#FFFFFF;--p-ink:#1F1D18;--p-muted:#5E5A50;--p-line:#E7E2D6;--p-gold:#7A5A0C;--p-soft:#FBF3DE;--p-ok:#1E5A2B;--p-no:#8C1D16;--p-maybe:#7A5A0C;color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--p-bg:#0B1022;--p-card:#141B36;--p-ink:#F3F1EA;--p-muted:#AEB6C8;--p-line:#2A3252;--p-gold:#E8B83A;--p-soft:#2B2615;--p-ok:#9BD3AA;--p-no:#F4A49B;--p-maybe:#F2C14E;color-scheme:dark}}
:root[data-theme="dark"]{--p-bg:#0B1022;--p-card:#141B36;--p-ink:#F3F1EA;--p-muted:#AEB6C8;--p-line:#2A3252;--p-gold:#E8B83A;--p-soft:#2B2615;--p-ok:#9BD3AA;--p-no:#F4A49B;--p-maybe:#F2C14E;color-scheme:dark}
*{box-sizing:border-box}
body{margin:0;background:var(--p-bg);color:var(--p-ink);font:16px/1.6 Inter,system-ui,sans-serif}
main{max-width:1120px;margin:0 auto;padding:40px 20px 90px}
.doc h1{font:600 clamp(30px,5vw,46px)/1.12 Fraunces,Georgia,serif;margin:0 0 10px;text-wrap:balance}
.doc code{font-size:.9em;overflow-wrap:anywhere}
.doc>section>h2{font:600 28px/1.2 Fraunces,Georgia,serif;margin:56px 0 6px;text-wrap:balance}
.doc h3.sec{font:600 18px/1.3 Inter,sans-serif;margin:30px 0 8px}
.doc p,.doc li{max-width:72ch}
.intro{color:var(--p-muted);margin:0 0 14px}
.status{display:inline-block;background:var(--p-soft);color:var(--p-gold);border-radius:999px;padding:4px 14px;font-weight:600;font-size:14px;margin-bottom:16px}
.verdict{background:var(--p-card);border:1px solid var(--p-line);border-left:5px solid var(--p-gold);border-radius:16px;padding:18px 22px;margin-top:22px}
.verdict p{margin:.35em 0}
nav{display:flex;flex-wrap:wrap;gap:8px;margin-top:22px}
nav a{color:var(--p-gold);text-decoration:none;border:1px solid var(--p-line);border-radius:999px;padding:5px 13px;font-size:14px;font-weight:600}
nav a:focus-visible,a:focus-visible{outline:2px solid var(--p-gold);outline-offset:2px}
.tw{overflow-x:auto;border:1px solid var(--p-line);border-radius:16px;background:var(--p-card);margin:14px 0}
table{border-collapse:collapse;width:100%;font-size:14.5px;min-width:620px}
th,td{text-align:left;vertical-align:top;padding:11px 14px;border-top:1px solid var(--p-line)}
thead th{border-top:0;font-size:13px;color:var(--p-muted)}
.tag{display:inline-block;font-size:12px;font-weight:600;border:1px solid currentColor;border-radius:999px;padding:1px 9px;white-space:nowrap}
.tag.doc-{color:var(--p-ok)}.tag.news{color:var(--p-maybe)}.tag.test{color:var(--p-no)}
a{color:var(--p-gold)}
.boards{display:flex;flex-wrap:wrap;gap:28px 24px;align-items:flex-start;margin-top:14px}
figure{margin:0;max-width:100%}
.frame{position:relative;overflow:hidden;width:100%}
.board{transform-origin:0 0;position:absolute;left:0;top:0}
figcaption{padding-top:10px;font-size:14px;color:var(--p-muted);line-height:1.5}
figcaption b{display:block;color:var(--p-ink);font-size:15.5px}
.feat{columns:2 340px;column-gap:36px}
.feat li{break-inside:avoid;margin-bottom:5px}
ol.q{padding-left:0;list-style:none;counter-reset:q;display:flex;flex-direction:column;gap:12px}
ol.q li{counter-increment:q;background:var(--p-card);border:1px solid var(--p-line);border-radius:14px;padding:13px 18px 13px 56px;position:relative;max-width:none}
ol.q li:before{content:counter(q);position:absolute;left:18px;top:13px;font:600 20px Fraunces,Georgia,serif;color:var(--p-gold)}
ol.q p{margin:.2em 0}
.rec{color:var(--p-gold);font-weight:600}
body.shot{background:transparent}
body.shot main{padding:0;max-width:none;margin:0}
body.shot .doc>*:not(.keep),body.shot .keep:not(figure)>*:not(.keep),body.shot figcaption,body.shot figure:not(.keep){display:none!important}
body.shot .boards{margin:0;gap:0}
"""

SOURCES = {
    "notes": "https://www.meta.com/help/quest/172903867975450/",
    "feat": "https://developers.meta.com/horizon/documentation/android-apps/features-overview",
    "ban": "https://developers.meta.com/horizon/resources/permissions-prohibited/",
    "rev": "https://developers.meta.com/horizon/resources/permissions-review-required/",
    "man": "https://developers.meta.com/horizon/resources/publish-mobile-manifest",
    "loc": "https://developers.meta.com/horizon/documentation/native/android/move-location/",
    "pwa": "https://developers.meta.com/horizon/documentation/web/pwa-packaging",
    "anchor": "https://communityforums.atmeta.com/questions-and-discussions-26/spatial-sdk-persistent-spatial-anchors-create-save-load-roadmap-182234",
    "v81": "https://www.uploadvr.com/quest-v81-new-immersive-home-window-anchoring-quickplay/",
    "head": "https://github.com/software-mansion-labs/expo-horizon/blob/main/expo-horizon-location/README.md",
    "hybrid": "https://developers.meta.com/horizon/documentation/android-apps/spatial-sdk/hybrid-apps-overview/",
    "oxr": "https://developers.meta.com/horizon/documentation/native/android/openxr-lsa-persist-content/",
    "scene": "https://developers.meta.com/horizon/reference/spatial-sdk/v0.15.0/com_meta_spatial_runtime_scene/",
    "feature": "https://developers.meta.com/horizon/reference/spatial-sdk/v0.15.0/com_meta_spatial_core_spatialfeature/",
    "pass": "https://developers.meta.com/horizon/documentation/android-apps/spatial-sdk/spatial-sdk-passthrough/",
    "mruk": "https://developers.meta.com/horizon/documentation/android-apps/spatial-sdk/spatial-sdk-mruk/",
    "iap": "https://developers.meta.com/horizon/documentation/android-apps/ps-iap/",
    "addons": "https://developers.meta.com/horizon/resources/add-ons-setup/",
    "age": "https://developers.meta.com/horizon/resources/age-groups/",
    "notif": "https://developers.meta.com/horizon/documentation/android-apps/port-an-existing-app/",
}


def a(key, text):
    return f'<a href="{SOURCES[key]}">{text}</a>'


def tag(kind):
    return {"doc": '<span class="tag doc-">Meta docs</span>', "news": '<span class="tag news">Reported</span>',
            "test": '<span class="tag test">Needs a headset</span>'}[kind]


def table(head, rows_):
    h = "".join(f"<th>{x}</th>" for x in head)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows_)
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'


def verdict():
    return '''<div class="verdict">
<p><b>One native Kotlin app with two kinds of screen.</b> The clock is an ordinary Quest window (Jetpack Compose): you push it onto a wall or leave it over your desk, it runs beside other apps, and Android alarms call the adhan. The Qibla check is a short see-through view (Meta Spatial SDK), because only that kind of view knows which way your head is turned.</p>
<p>The main face is the <b>astrolabe</b> from the logo; the plain clock stays as a choice in Settings. Tips use Meta's own in-app purchase, under Settings › About only.</p>
<p><b>The honest limits:</b> a Quest that is asleep, taken off or powered down cannot be relied on to sound anything. Whether the window returns to the same wall after a restart, and whether a saved Qibla is found again every time, can only be proven on a real headset.</p></div>'''


def limits():
    rows_ = [
        ["Can a window stay on a wall?", f"Yes. Windows open in the room, and one moved close to a wall snaps onto it (Horizon OS 2.1, improved in 2.9, October 2026). {a('notes', 'Release notes')}.", tag("doc")],
        ["Does it come back after a restart?", f"Unknown now. In 2025 windows pinned with the Anchor button {a('v81', 'survived a reboot')}; 2.9 removed that button and Meta's notes say nothing about restarts.", tag("test")],
        ["Can the app place itself, or know its wall?", "No. A window app has no say in where it goes and cannot tell where it is. On a desk it floats; snapping is to walls.", tag("doc")],
        ["Window sizes and see-through", f"320 × 500 dp at the smallest, 1600 × 960 at the largest. {a('feat', 'Platform features')}. We design the clock window with a solid back; the see-through astrolabe is the Qibla view.", tag("doc")],
        ["Sound while another app is in front", f"Background audio with system media controls is a supported pattern. {a('feat', 'Platform features')}. How it behaves over a game or film is untested.", tag("doc") + " " + tag("test")],
        ["Alarms while the window is closed", f"Standard Android exact alarms; the exact-alarm permissions are on neither the {a('ban', 'prohibited')} nor the {a('rev', 'review')} list. We found no Meta page saying how reliably they fire.", tag("test")],
        ["Headset asleep, off your head, or powered off", "Promise nothing. A powered-off Quest cannot ring. A sleeping one may or may not run an alarm, and its speakers sit by your ears. Late alerts are not played.", tag("test")],
        ["After a restart", f"Alarms must be set again at start-up, which needs a permission Meta {a('rev', 'reviews')} (we explain it at submission).", tag("doc")],
        ["Pop-up notifications", f"Meta asks apps to use its own dashboard messages and {a('rev', 'reviews')} the notification permission; those are server messages and cannot time a prayer offline. See your decisions.", tag("doc") + " " + tag("test")],
        ["Do Not Disturb override", f"{a('ban', 'Prohibited')}. We always follow the headset's setting; there is no break-through switch.", tag("doc")],
        ["Location", f"Wi-Fi location only, only while the app is in use; {a('loc', 'no GPS, no background location')}. We ask for approximate location. A move is noticed when the app opens.", tag("doc")],
        ["Compass", f"No usable north. {a('head', 'A third-party library reports')} no magnetometer or heading for window apps; we found no Meta compass API. So you show the headset the direction once.", tag("news")],
        ["Knowing which way you face", f"A window app gets no head direction. An immersive view does ({a('scene', 'viewer pose')}), with your room visible through {a('pass', 'passthrough')}. One app may hold both: {a('hybrid', 'hybrid apps')}.", tag("doc")],
        ["Remembering the Qibla in a room", f"The headset's spatial anchors can be saved and found again ({a('oxr', 'native anchor calls')}). The immersive toolkit has no save call of its own that we found, but it lets an app {a('feature', 'switch on those extensions')} and {a('scene', 'hands over the session')} (marked experimental). We would write that small piece. Fallback: tie the direction to a wall from the headset's room scan ({a('mruk', 'Meta room scan kit')}), which needs a scan and one more permission.", tag("doc") + " " + tag("test")],
        ["Does the Qibla view disturb the clock window?", f"Meta's {a('hybrid', 'hybrid guide')} has the app close its window on the way in and reopen it in Home on the way out. Whether it lands on the same wall is not stated.", tag("test")],
        ["Taking tips", f"Only Meta's {a('iap', 'in-app purchase')}. It needs a {a('iap', 'Data Use Checkup')} for the user ID and in-app purchases, and an uploaded build, before anything can be bought, even by test users.", tag("doc")],
        ["Age group", f"A mixed-ages app (10 and up) must also {a('age', 'ask Meta for the age category')}. A teens-and-adults app (13 and up) need not.", tag("doc")],
        ["Store requirements", f"Target Android 14 (API 34), declare supported headsets, keep the launch screen out of recents. {a('man', 'Manifest rules')}.", tag("doc")],
    ]
    return table(["Question", "What we found (6 December 2026)", "How sure"], rows_)


def stacks():
    rows_ = [
        ["<b>Window clock + see-through Qibla view, one native app</b><br><span class='rec'>Recommended</span>", "Clock snaps to walls and runs beside other apps; Qibla tied to a room anchor", "Android alarms and background audio; works offline", "Two kinds of screen to build; the Qibla view needs a real headset to prove"],
        ["Window app only", "Same clock", "Same", "Cannot know which way you face, so no red / gold indicator. No longer enough"],
        ["Immersive wall clock (all Spatial SDK)", "Exactly where you put it, and could be see-through", "Same alarms underneath", "Only one immersive app runs: the clock vanishes when you open a game. Possible later as an extra wall mode"],
        ["Web app in a store wrapper (PWA / TWA, as Global Quran)", f"2D: a window like native. 3D: immersive. {a('pwa', 'Meta packaging')}", "No scheduled alerts once closed; web push needs our server at prayer time", "Breaks the offline rule. Rejected"],
    ]
    return table(["Option", "Placement", "Alerts", "Catch"], rows_)


def store():
    ids = [("com.muslimsalat.quest.tip3", "A small tip", "$2.99"), ("com.muslimsalat.quest.tip10", "A kind tip", "$9.99"),
           ("com.muslimsalat.quest.tip25", "A generous tip", "$24.99"), ("com.muslimsalat.quest.tip50", "A very generous tip", "$49.99")]
    t = table(["Add-on SKU (consumable)", "Name", "Price"], [[f"<code>{i}</code>", n, p] for i, n, p in ids])
    return (t + f"""<p>Description for all four: "An optional one-time tip toward MuslimSalat's upkeep. It unlocks nothing; every feature is free." Not shown as separate store items. Review screenshot: the Support screen. {a('addons', 'Add-on setup')}.</p>
<h3 class="sec">What only you can do, in this order</h3><ol>
<li>Meta organisation details, financial account and payee. A paid add-on cannot be saved without them.</li>
<li>Upload the first build to a test channel (I prepare it; you sign in, and I ask before any upload).</li>
<li>Age group self-certification, then the Data Use Checkup: request <b>User ID</b> and <b>In-app purchases and/or downloadable content</b>, answer the data handling questions, submit. In Global Quran the add-ons stayed drafts until this was approved.</li>
<li>Create and publish the four add-ons. Global Quran's notes: publishing locks the price for 30 days.</li>
<li>Publish a privacy policy page that describes the purchase (Meta takes the payment; the app receives your Meta user ID and a one-time purchase token, uses it, and stores nothing about it), the place sent to muslimsalat.com, server logs and how to ask for deletion. It must never say "we collect nothing".</li>
<li>Test with Meta test users and Meta's test cards only. Never a real purchase.</li></ol>
<p>The app works fully without any of this: the Support row stays hidden until the store returns a product. One switch, <code>SUPPORT_ENABLED</code>, turns it off.</p>""")


FEATURES = [
    "<b>Astrolabe face (default)</b>: a 24-hour dial with the brass rim, rete and throne of the logo; a band of prayer periods with a bead at each time, the next one ringed; a rule carrying the sun (a crescent at night); the countdown at its heart; Arabic prayer names and Hijri date",
    "<b>Simple face (option)</b>: the plain clock with the biggest countdown; same times, alerts and rules",
    "Compact (320 × 500) and large (1024 × 640) layouts, chosen by the window's size; dark, light or system theme",
    "\"Times: your local mosque\" on the clock; no method or Asr is sent unless you choose one",
    "Adhan, chime, silent notice or off for each prayer, with set all; sunrise never has an adhan",
    "Full bundled adhan (3:21 after trimming the silence) while the astrolabe's band fills; Stop on the window, in the pop-up and in system media controls",
    "Pre-prayer reminder (off, 5 to 30 minutes) and app volume",
    "Ramadan turns itself on: day counter, Suhoor reminder (chime), Imsak (chime), Iftar as the one Maghrib alert, Hijri adjustment",
    "Friday: Jumu'ah",
    "Offline first: month cached (next month and Ramadan when near), every alert scheduled on the headset",
    "Alarms restored after a restart; times refetched on new month, place or time zone change; times shown in the place's own zone",
    "Approximate Wi-Fi location or city search with saved places",
    "<b>See-through Qibla</b>: a floating astrolabe sight, a second one laid on your floor and a mihrab on the Qibla line; red with turn left / turn right and degrees off; green and gold \"Qibla ahead\" within 5° (red again past 7°), one soft tone and a controller buzz",
    "Qibla set once per room by phone compass or prayer mat (recommended), the sun, or north, and saved to a spatial anchor; \"Set Qibla again for this room\" instead of a guess; bearing and distance always",
    "Placing guide and an honest \"what stays, what sounds\" screen",
    "Updates: data version refetches silently; new version, required update and notice banners; the Meta Horizon Store does the updating",
    "Support MuslimSalat: four optional tips under Settings › About; they unlock nothing",
    "Languages follow the system, reusing the website's strings",
    "No account, ads or tracking",
]

QUESTIONS = [
    ("The look", "Astrolabe as the main face, the simple clock as the option, and the see-through astrolabe for Qibla. Say what should change.", "Approve"),
    ("The stack", "One native app: window clock, short see-through Qibla view (Meta Spatial SDK plus a small native piece for the room anchor), Meta's Platform SDK for tips.", "Approve"),
    ("Package name", "<b>com.muslimsalat.quest</b> (tips end in .tip3, .tip10, .tip25, .tip50), with a new signing key kept in <code>~/.ms-signing/quest/</code> outside every repo. The shared spec suggests com.muslimsalat.app for other platforms. It cannot change after the first upload.", "com.muslimsalat.quest"),
    ("Age group", "Teens and adults (13+): no age check to build, no extra data to declare. Mixed ages (10+): younger children can have it, but the app must ask Meta for the age category, declare that too, follow children's privacy law, and we would hide Support from child accounts. You make the self-certification. This changes my first suggestion, because of the tips.", "Teens and adults for 1.0"),
    ("A headset to test on", "Do you have a Quest 3 or 3S we can install on over USB? The saved Qibla, passthrough, placement after restart, sleep and pop-ups over other apps cannot be proven without it. Without one, 1.0 would ship Qibla as bearing and distance, with the see-through view switched on after a headset pass.", "Test before submitting"),
    ("Sun method", "Offer it only while the sun is between 3° and 60° high; higher up it is too hard to aim.", "Yes"),
    ("North method", "Let the app correct a plain magnetic compass to true north, using the public-domain World Magnetic Model bundled in the app.", "Yes"),
    ("Pop-up notifications", "(a) Ask for Android's notification permission and explain to Meta's reviewers that these are on-device prayer alerts. (b) Use Meta's own on-device pop-up from the Platform SDK, which the tips bring in anyway. The adhan sound and Stop in the app work either way.", "(a), fall back to (b) if Meta refuses"),
    ("Late alerts", "If an alert is more than 5 minutes late because the headset slept, play nothing and list what passed.", "Yes"),
    ("Imsak equal to Fajr", "Still open for every app: when equal, one \"Fajr · suhoor ends\" row and one alert; the Suhoor reminder counts back from it.", "Merge"),
    ("Fajr adhan", "Do you have a Fajr recording with \"as-salatu khayrun min an-nawm\"? Until then Fajr uses the one recording.", "Send one when you can"),
]

SERVER = [
    "<code>muslimsalat.com/api/apps.json</code> is not live yet (6 December: it answers as an unknown place). The app treats that as \"no news\"; the update banners need it deployed.",
    "There is no privacy policy page: <code>muslimsalat.com/privacy</code> shows prayer times for a place called Privacy. The store needs one before submission, worded to match the Data Use Checkup, tips included.",
    "The Quest API key waits on migration 000043. The API answers without it.",
]


def render(art, sections):
    img_vars = "".join(f"--img-{k}:url({v});" for k, v in art.items())
    nav = "".join(f'<a href="#{sid}">{title}</a>' for sid, title, _, _ in sections)
    secs = []
    for sid, title, intro, bs in sections:
        figs = "".join(
            f'<figure id="f-{x["id"]}" style="width:{x["w"] if x["w"] < 1000 else 1080}px"><div class="frame" data-w="{x["w"]}" data-h="{x["h"]}" style="aspect-ratio:{x["w"]}/{x["h"]}">'
            f'<div class="board" id="b-{x["id"]}" style="width:{x["w"]}px;height:{x["h"]}px">{x["html"]}</div></div>'
            f'<figcaption><b>{x["title"]}</b>{x["note"]}</figcaption></figure>' for x in bs)
        i = f'<p class="intro">{intro}</p>' if intro else ""
        secs.append(f'<section id="{sid}"><h2>{title}</h2>{i}<div class="boards">{figs}</div></section>')
    feats = "".join(f"<li>{f}</li>" for f in FEATURES)
    qs = "".join(f'<li><b>{t}</b><p>{body}</p><p class="rec">Suggested: {rec}</p></li>' for t, body, rec in QUESTIONS)
    srv = "".join(f"<li>{s}</li>" for s in SERVER)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>MuslimSalat Quest Design</title>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>{PAGE_CSS}
:root{{{img_vars}}}
{APP_CSS}</style></head><body><main><div class="doc">
<header><span class="status">Waiting for your approval · no app code yet</span>
<h1>A prayer astrolabe for your room</h1>
<p class="intro">MuslimSalat for Meta Quest: design, feature list, stack and platform limits. 6 December 2026.</p>
{verdict()}
<nav>{nav}<a href="#limits">What Quest allows</a><a href="#stack">Stack</a><a href="#store">Tips set-up</a><a href="#features">Features</a><a href="#questions">Your decisions</a></nav></header>
{"".join(secs)}
<section id="limits"><h2>What Quest allows</h2><p class="intro">"Reported" means press or a third party. "Needs a headset" means we will not claim it until it is seen on a device.</p>{limits()}</section>
<section id="stack"><h2>Stack</h2>{stacks()}
<p>Planned: Kotlin and Compose for the window; Meta Spatial SDK for the Qibla view only; Meta's Platform SDK for tips; no Google services. Permissions: internet, approximate location, exact alarm, start at boot, media playback in the background, notifications, and Meta's spatial anchor permission. No camera, microphone or room scan. Build order: clock and alerts first, then Qibla, then tips. Tests: unit tests (time zones, scheduling, Ramadan, one Iftar alert, updates, Qibla and sun directions) and screenshots on an Android emulator at both sizes, then Meta's Spatial Simulator. The Immersive Web Emulator does not apply to a native app.</p></section>
<section id="store"><h2>Tips: store set-up</h2>{store()}</section>
<section id="features"><h2>Features in 1.0</h2><ul class="feat">{feats}</ul></section>
<section id="questions"><h2>Your decisions</h2><ol class="q">{qs}</ol>
<h3 class="sec">Needed from the website side before release</h3><ul>{srv}</ul></section>
</div></main>
<script>
(function(){{
 var shot = location.hash.indexOf('#shot-')===0 ? location.hash.slice(6) : '';
 if(shot){{ var f=document.getElementById('f-'+shot); if(f){{ document.body.classList.add('shot'); f.classList.add('keep'); f.style.width=f.querySelector('.frame').dataset.w+'px';
   for(var n=f.parentElement;n&&!n.classList.contains('doc');n=n.parentElement)n.classList.add('keep'); }} }}
 function fit(){{ document.querySelectorAll('.frame').forEach(function(fr){{ var s=fr.clientWidth/fr.dataset.w; if(s>0) fr.firstElementChild.style.transform='scale('+s+')'; }}); }}
 fit(); addEventListener('resize',fit);
 if(window.ResizeObserver) new ResizeObserver(fit).observe(document.querySelector('main'));
}})();
</script></body></html>'''
