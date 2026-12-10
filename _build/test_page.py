import asyncio, json, sys
from playwright.async_api import async_playwright

import os
URL = "file://" + os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "index.html"))
ANSWERS = {
 "l0_secret":"microbiome-ready","l1_nfiles":"16","l1_meta_rows":"8","l1_treat":"4","l1_s01reads":"2140",
 "l1_header":"@M05412:118:000000000-LBX7K:1:1101:15360:8452 2:N:0:3","l1_bacteroides":"3",
 "l2_total_reads":"16,117","l2_min_sample":"s04","l2_md5":"S06_R2.fastq.gz","l2_phyla":"6","l2_short":"229","l2_sum_s02":"15233",
 "l3_seqkit":"558,100","l3_apptainer":"1724","l4_array":"S03","l4_pending_ayse":"4","l4_exit":"137","l5_nf_total":"14875",
 "l6_shannon":"2.535","l6_bray":"0,454","l7_filtered_asvs":"46","l7_min_depth":"9755","l7_top_genus_treat":"Streptococcus",
 "l7_host_m02":"18.4","l7_top_species_m03":"Segatella copri","l7_akk_m04":"90731","g_status":"M","g_ignore":"18","g_merge":"3","p_age":"4","p_filter":"2","r_bmi":"26,95","h_module":"1.21","qc_lowest":"P07","qc_mismatch":"P09","qc_adapter":"4","qc_gc":"M02","sra_len":"500","sra_pairs":"300","sra_qual":"2"}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width":1440,"height":900}, reduced_motion="reduce")
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("pageerror", lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(800)
        await pg.screenshot(path="/tmp/shot_hero_light.png")
        # wrong answer first
        res = {}
        await pg.fill("#l1_nfiles input", "15"); await pg.click("#l1_nfiles .check")
        res["wrong_rejected"] = "no" in (await pg.get_attribute("#l1_nfiles .fb", "class"))
        for k, v in ANSWERS.items():
            await pg.fill(f"#{k} input", v); await pg.click(f"#{k} .check")
            cls = await pg.get_attribute(f"#{k} .fb", "class")
            res[k] = "ok" in cls
        bad = [k for k, v in res.items() if not v]
        print("answers failing:", bad)
        # replay
        n = await pg.eval_on_selector("#r4_truba", "e => e.querySelectorAll('.step').length")
        for _ in range(n+1): await pg.click("#r4_truba .rp-next")
        print("replay solved:", await pg.eval_on_selector("#r4_truba", "e => e.classList.contains('solved')"))
        # quiz all correct
        for qq in await pg.query_selector_all("#q1 .qq"):
            a = await qq.get_attribute("data-a"); await (await qq.query_selector(f'.opt[data-k="{a}"]')).click()
        print("quiz solved:", await pg.eval_on_selector("#q1", "e => e.classList.contains('solved')"))
        await pg.click("#l0-why .mark-btn")
        print("ring:", await pg.inner_text("#ringPct"))
        # persistence
        await pg.reload(); await pg.wait_for_timeout(500)
        print("after reload ring:", await pg.inner_text("#ringPct"), "l0 solved:", await pg.eval_on_selector("#l0_secret", "e=>e.classList.contains('solved')"))
        # lang + theme
        await pg.click("#langBtn"); await pg.click("#themeBtn"); await pg.wait_for_timeout(300)
        print("lang:", await pg.get_attribute("html","data-lang"), "theme:", await pg.get_attribute("html","data-theme"))
        await pg.screenshot(path="/tmp/shot_hero_dark_en.png")
        await pg.evaluate("document.querySelector('#roadmap').scrollIntoView()"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/tmp/shot_roadmap_dark.png")
        await pg.click('#paths button[data-path="p16s"]'); await pg.wait_for_timeout(200)
        print("path highlighted:", await pg.eval_on_selector_all(".lcard.inpath", "els => els.map(e => e.dataset.lv)"))
        await pg.screenshot(path="/tmp/shot_path.png", full_page=False)
        await pg.evaluate("document.querySelector('#r7_shotgun').scrollIntoView()"); await pg.wait_for_timeout(200)
        for _ in range(3): await pg.click("#r7_shotgun .rp-next")
        await pg.evaluate("window.scrollBy(0,-120)"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/tmp/shot_replay_dark.png")
        # export
        async with pg.expect_download() as dl:
            await pg.click("#ringBtn"); await pg.click("#mExport")
        d = await dl.value; path = await d.path(); data = json.load(open(path))
        print("export items done:", sum(1 for v in data["items"].values() if v.get("done")))
        # light TR content shots
        await pg.click("#langBtn"); await pg.click("#themeBtn")
        await pg.evaluate("document.querySelector('#course-terminal').scrollIntoView()"); await pg.wait_for_timeout(300)
        await pg.screenshot(path="/tmp/shot_level1_light.png")
        await pg.evaluate("document.querySelector('#l2_md5').scrollIntoView()"); await pg.evaluate("window.scrollBy(0,-100)")
        await pg.click("#l2_md5 .ex-tools .linkbtn:nth-child(2)"); await pg.wait_for_timeout(200)
        await pg.screenshot(path="/tmp/shot_ex_light.png")
        # mobile
        m = await b.new_page(viewport={"width":390,"height":844}, reduced_motion="reduce"); await m.goto(URL); await m.wait_for_timeout(500)
        await m.screenshot(path="/tmp/shot_mobile.png")
        await m.evaluate("document.querySelector('#l1_header').scrollIntoView()"); await m.wait_for_timeout(200)
        await m.screenshot(path="/tmp/shot_mobile_ex.png")
        print("errors:", errs)
        await b.close()
asyncio.run(main())
