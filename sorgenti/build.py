#!/usr/bin/env python3
"""
Ricompone i sorgenti in un unico file HTML autonomo, incorporando le immagini
come data URI (cosi' il sito resta un file solo, senza cartelle da portarsi dietro).
Il blocco SEO sta in head.html, i dati strutturati in schema.html.

Uso:  python3 build.py
"""
import base64
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT_FULL = HERE.parent / "unicesd-olympo.html"
OUT_ARTIFACT = HERE / "artifact.html"

IMAGES = {
    "__IMG_LOGO__": "img/logo-light-480.webp",          # bianco, per preloader e footer (fondo scuro)
    "__IMG_LOGO_NAVY__": "img/logo-navy-480.webp",     # navy, per l'header del tema chiaro
    "__IMG_FOUNDER_NEW__": "img/founder-cers.webp",
    "__IMG_PRESS__": "img/press-cover.jpg",
    "__IMG_GRUPPO__": "img/gruppo-olympo.webp",
    "__IMG_PROTO__": "img/master-protocollo.jpg",
    "__IMG_PEGASO__": "img/pegaso-evento.jpg",
    "__IMG_JANUS__": "img/partner/janus.webp",
    "__IMG_JANUS_BROCHURE__": "img/janus/janus-brochure.webp",
    "__IMG_JANUS_ROADMAP__": "img/janus/janus-roadmap.webp",
    "__IMG_JANUS_PDAY__": "img/janus/janus-partnerday.webp",
    "__IMG_JANUS_P1__": "img/janus/janus-pg-nascita.webp",
    "__IMG_JANUS_P2__": "img/janus/janus-pg-modello.webp",
    "__IMG_JANUS_P3__": "img/janus/janus-pg-corsi.webp",
    "__IMG_JANUS_P4__": "img/janus/janus-pg-risultati.webp",
    "__IMG_JANUS_P5__": "img/janus/janus-pg-staff.webp",
    "__IMG_ASDP__": "img/partner/pegaso-athletic.webp",
    "__IMG_UPM__": "img/partner/mauriziana.webp",
    "__IMG_YHANK__": "img/partner/yhank.webp",
    "__IMG_EUROFORM__": "img/partner/euroform.webp",
    "__IMG_LUXIUM__": "img/partner/luxium.webp",
    "__IMG_ISET__": "img/partner/iset.webp",
    "__IMG_GIURECOFORM__": "img/partner/giurecoform.webp",
    "__IMG_ISET_PROD__": "img/iset-produzione.webp",
    "__IMG_ISET_CTRL__": "img/iset-controllo.webp",
    "__IMG_CEFALU_RENDER__": "img/cefalu-render.webp",
    "__IMG_CEFALU_AEREA__": "img/cefalu-aerea.webp",
    "__IMG_VILLA__": "img/villa-ricettivo.webp",
    "__IMG_MADONIE__": "img/madonie-terreni.webp",
    "__IMG_KALOS_MAG__": "img/kalos-magazzino.webp",
    "__IMG_KALOS_ETI__": "img/kalos-etichetta.webp",
    "__IMG_TEATRO__": "img/teatro-massimo.webp",
    "__IMG_LISBOA__": "img/lisboa-sede.webp",
    "__IMG_LICATA_LOC__": "img/global-campus-licata.webp",
    "__IMG_LICATA_UFF__": "img/licata-ufficio.webp",
    "__IMG_AGRIGENTO_LOC__": "img/agrigento-capimed-locandina.webp",
    "__IMG_AGRIGENTO_SEDE__": "img/agrigento-sede.webp",
    "__IMG_ECP__": "img/ecp-sedi.webp",
    "__IMG_KALOS__": "img/partner/biokalos.webp",
    "__IMG_HASHTAG__": "img/partner/hashtag.webp",
    "__IMG_UNISCUOLE__": "img/partner/uniscuole.webp",
    "__IMG_SIULP__": "img/partner/siulp.webp",
    "__IMG_EREMITA__": "img/partner/eremita.webp",
    "__IMG_ECCELLENZE__": "img/eccellenze.webp",
    "__IMG_PREMIAZIONE__": "img/premiazione.webp",
    "__IMG_SIULP_LOC__": "img/siulp-locandina.webp",
    "__IMG_FNC__": "img/fnc-cover.webp",
    "__IMG_EREMITA_COVER__": "img/eremita-cover.webp",
    "__IMG_LIBROSEDI__": "img/libro-sedi.webp",
    "__IMG_EFFETTOTRE__": "img/effettotre.webp",
    "__IMG_CONVENTION__": "img/eventi/convention-18set2026.webp",
    "__IMG_PROGRAMMA__": "img/eventi/programma-18set2026.webp",
    "__IMG_MONOGRAFIA__": "img/monografia-cover.webp",
    "__IMG_POLARIS__": "img/partner/polaris.webp",
    "__IMG_ATHENA__": "img/partner/athena.webp",
    "__IMG_SWA_MED__": "img/swa-medicina.webp",
    "__IMG_SWA_IGIENE__": "img/swa-igiene.webp",
    "__IMG_SWA_ODO__": "img/swa-odontoiatria.webp",
    "__IMG_SWA_INF__": "img/swa-infermieristica.webp",
    # galleria "I came back" - Convention del 18 settembre 2026
    "__ICB_01__": "img/eventi/icb/icb-01.webp",
    "__ICB_02__": "img/eventi/icb/icb-02.webp",
    "__ICB_03__": "img/eventi/icb/icb-03.webp",
    "__ICB_04__": "img/eventi/icb/icb-04.webp",
    "__ICB_05__": "img/eventi/icb/icb-05.webp",
    "__ICB_06__": "img/eventi/icb/icb-06.webp",
    "__ICB_07__": "img/eventi/icb/icb-07.webp",
    "__ICB_08__": "img/eventi/icb/icb-08.webp",
    "__ICB_09__": "img/eventi/icb/icb-09.webp",
    "__ICB_10__": "img/eventi/icb/icb-10.webp",
    "__ICB_11__": "img/eventi/icb/icb-11.webp",
    "__ICB_12__": "img/eventi/icb/icb-12.webp",
    "__ICB_13__": "img/eventi/icb/icb-13.webp",
    "__ICB_14__": "img/eventi/icb/icb-14.webp",
    "__ICB_15__": "img/eventi/icb/icb-15.webp",
    "__ICB_16__": "img/eventi/icb/icb-16.webp",
    "__ICB_17__": "img/eventi/icb/icb-17.webp",
    "__ICB_18__": "img/eventi/icb/icb-18.webp",
    "__ICB_19__": "img/eventi/icb/icb-19.webp",
    "__ICB_20__": "img/eventi/icb/icb-20.webp",
    "__ICB_21__": "img/eventi/icb/icb-21.webp",
    "__ICB_22__": "img/eventi/icb/icb-22.webp",
    "__ICB_23__": "img/eventi/icb/icb-23.webp",
    "__ICB_24__": "img/eventi/icb/icb-24.webp",
    "__ICB_25__": "img/eventi/icb/icb-25.webp",
    "__ICB_26__": "img/eventi/icb/icb-26.webp",
    "__ICB_27__": "img/eventi/icb/icb-27.webp",
    "__ICB_28__": "img/eventi/icb/icb-28.webp",
    "__ICB_29__": "img/eventi/icb/icb-29.webp",
    "__ICB_30__": "img/eventi/icb/icb-30.webp",
    "__ICB_31__": "img/eventi/icb/icb-31.webp",
    "__ICB_32__": "img/eventi/icb/icb-32.webp",
    "__ICB_33__": "img/eventi/icb/icb-33.webp",
    "__ICB_34__": "img/eventi/icb/icb-34.webp",
    "__ICB_35__": "img/eventi/icb/icb-35.webp",
    "__ICB_36__": "img/eventi/icb/icb-36.webp",
    "__ICB_37__": "img/eventi/icb/icb-37.webp",
    "__ICB_38__": "img/eventi/icb/icb-38.webp",
    # logo del fotografo ufficiale, sotto la galleria
    "__IMG_STRINO__": "img/tony-strino.webp",
    # logo 600px per i dati strutturati (Google Knowledge Panel)
    "__IMG_LOGO_SCHEMA__": "img/logo-schema.png",
    # CESD - Centro Studi Salvo D'Acquisto: logo, galleria e fotogrammi dei video
    "__IMG_CESD_LOGO__": "img/cesd/cesd-logo.webp",
    "__CESD_01__": "img/cesd/cesd-01.webp",
    "__CESD_02__": "img/cesd/cesd-02.webp",
    "__CESD_03__": "img/cesd/cesd-03.webp",
    "__CESD_04__": "img/cesd/cesd-04.webp",
    "__CESD_05__": "img/cesd/cesd-05.webp",
    "__CESD_06__": "img/cesd/cesd-06.webp",
    "__CESD_07__": "img/cesd/cesd-07.webp",
    "__CESD_08__": "img/cesd/cesd-08.webp",
    "__CESD_09__": "img/cesd/cesd-09.webp",
    "__CESD_10__": "img/cesd/cesd-10.webp",
    "__CESD_11__": "img/cesd/cesd-11.webp",   # targa del circolo CESD di Comiso (2008)
    "__CESD_VP1__": "img/cesd/cesd-video-1.webp",
    "__CESD_VP2__": "img/cesd/cesd-video-2.webp",
    # La Voce dell'Olympo - notizie e popup delle ultime news
    "__IMG_VO_NICCOLI__": "img/voce/niccoli-addetto-stampa.webp",
    # Area riservata, iscrizione, Janus in evidenza, evento del 31 ottobre 2026 (era 24 ottobre)
    "__IMG_JANUS_FLY__": "img/janus/janus-sede-560.webp",
    "__IMG_ECOSISTEMA__": "img/ecosistema-unicesd-feip.webp",
    "__IMG_PROGRAMMA_31OTT__": "img/eventi/programma-31ott2026.webp",
    "__IMG_GENTILEZZA_12OTT__": "img/eventi/gentilezza-12ott2026.webp",
    # 11 ottobre 2026: notizie da Trieste (7 e 9 ottobre) e partner accreditato Mnemosine
    "__IMG_VO_TS_GENERALI__": "img/voce/trieste-generali-9ott2026.webp",
    "__IMG_VO_TS_LOCANDINA__": "img/voce/trieste-generali-locandina.webp",
    "__IMG_VO_TS_SAMER__": "img/voce/trieste-samer-di-carlo.webp",
    "__IMG_VO_TS_CAMPUS__": "img/voce/trieste-campus.webp",
    "__IMG_VO_TS_PANTECCA__": "img/voce/trieste-pantecca-ufficio.webp",
    "__IMG_VO_TS_AULA__": "img/voce/trieste-aula-consiliare.webp",
    "__IMG_MNEMOSINE__": "img/partner/mnemosine.webp",
    # 17 ottobre 2026: EVE, Capimed, Tecnocasa, Olympo Green
    "__IMG_VO_EVE__": "img/voce/eve-ricerca-scientifica.webp",
    "__IMG_VO_PACCHETTO__": "img/voce/pacchetto-stampa-proposta.webp",
    "__IMG_VO_LICATA_INAUG__": "img/voce/licata-inaugurazione-8nov2026.webp",
    "__IMG_VO_AFEIP_BUCALO__": "img/voce/afeip-20anni-bucalo.webp",
    "__IMG_VO_AFEIP_PLATEA__": "img/voce/afeip-20anni-platea.webp",
    "__IMG_VO_AFEIP_SALA__": "img/voce/afeip-20anni-sala.webp",
    # 13 dicembre 2026: mappa illustrata d'Italia (Poli aperti)
    "__IMG_ITALIA_ILLU__": "img/ai/italia-illustrata.webp",
    "__IMG_ITALIA_MARE__": "img/ai/italia-illustrata-mare.png",
    # 7 dicembre 2026: polo di Firenze, CemoForm (polo 00005)
    "__IMG_FIRENZE_LOC__": "img/voce/polo-firenze-locandina.webp",
    "__IMG_FIRENZE_SEDE__": "img/firenze-cemoform.webp",
    # 2 dicembre 2026: ECP Universo Humanitas Salerno (polo 00004)
    "__IMG_SALERNO_LOC__": "img/voce/ecp-salerno-locandina.webp",
    "__IMG_SALERNO_SEDE__": "img/salerno-lungomare.webp",
    "__IMG_HUMANITAS__": "img/partner/universo-humanitas.webp",
    # 13 dicembre 2026: Laurea Honoris Causa ISFOA a Calogero Di Carlo
    "__IMG_HON_DIPLOMA__": "img/voce/honoris-causa-di-carlo-diploma.webp",
    "__IMG_HON_CONSEGNA__": "img/voce/honoris-causa-di-carlo-consegna.webp",
    "__IMG_HON_CERIMONIA__": "img/voce/honoris-causa-cerimonia.webp",
    # 23 novembre 2026: Encomio Accademico con lode e resoconto Open Day osteopatia
    "__IMG_VO_ENCOMIO__": "img/voce/encomio-accademico-di-carlo.webp",
    "__IMG_VO_OSTEO_CONVEGNO__": "img/voce/openday-osteopatia-22nov2026-convegno.webp",
    "__IMG_VO_OSTEO_ENCOMIO__": "img/voce/openday-osteopatia-22nov2026-encomio.webp",
    # 20 novembre 2026: Open Day Diventa Osteopata, ISFOA-MCU Roma, 22 novembre
    "__IMG_OPENDAY_22NOV__": "img/eventi/openday-osteopatia-22nov2026.webp",
    # 19 novembre 2026: concorso Polizia di Stato (EIPASS), agente immobiliare in Romania
    "__IMG_VO_POLIZIA__": "img/voce/polizia-vice-ispettori-informatici.webp",
    "__IMG_VO_IMMOBILIARE_RO__": "img/voce/agente-immobiliare-romania.webp",
    # 12 novembre 2026: protocollo UNICESD Olympo - UET
    "__IMG_VO_UET__": "img/voce/unicesd-uet-protocollo.webp",
    # 8 novembre 2026: Conduttore di Impresa Agricola, inglese British Institutes
    "__IMG_VO_AGRICOLA__": "img/voce/conduttore-impresa-agricola.webp",
    "__IMG_VO_INGLESE_BIEB__": "img/voce/inglese-bambini-british-institutes.webp",
    "__IMG_VO_BIEB_BANNER__": "img/voce/british-institutes-unicesd.webp",
    "__IMG_BIEB__": "img/partner/british-institutes.webp",
    "__IMG_VO_ITALIANO_L2__": "img/voce/italiano-l2-capimed.webp",
    "__IMG_VO_KALOS_UFFICIO__": "img/voce/agro-bio-kalos-ufficio.webp",
    "__IMG_VO_HACCP__": "img/voce/haccp-alimentarista.webp",
    "__IMG_VO_CAPIMED__": "img/voce/capimed-agrigento.webp",
    "__IMG_VO_TECNOCASA__": "img/voce/tecnocasa-incontro.webp",
    "__IMG_VO_GREEN__": "img/voce/olympo-green-education.webp",
    "__IMG_EVE__": "img/partner/eve.webp",
    "__IMG_CAPIMED__": "img/partner/capimed.webp",
    "__IMG_LINK__": "img/partner/link.webp",
    "__IMG_OLYMPO_GREEN__": "img/partner/olympo-green.webp",
    "__IMG_RS_FV__": "img/ricerca/eve-fotovoltaico-utility.webp",
    "__IMG_RS_AM1__": "img/ricerca/eve-amianto-prima.webp",
    "__IMG_RS_AM2__": "img/ricerca/eve-amianto-dopo.webp",
    "__IMG_RS_BIO__": "img/ricerca/eve-biometano.webp",
    "__IMG_RS_TORCIA__": "img/ricerca/eve-torcia-biogas.webp",
    "__IMG_RS_FV2__": "img/ricerca/eve-fotovoltaico-professionale.webp",
}

# Sfondi generati con Higgsfield + globo animato: finiscono nel CSS e nel markup.
AI_ASSETS = {
    "__BG_GIURIS__": "img/ai/bg-giuris.webp",
    "__BG_ECONOMIA__": "img/ai/bg-economia.webp",
    "__BG_PSICO__": "img/ai/bg-psico.webp",
    "__BG_EDUCAZIONE__": "img/ai/bg-educazione.webp",
    "__BG_INFORMATICA__": "img/ai/bg-informatica.webp",
    "__BG_MOTORIE__": "img/ai/bg-motorie.webp",
    "__BG_MASTER__": "img/ai/bg-master.webp",
    "__BG_CERTIF__": "img/ai/bg-certif.webp",
    "__BG_SINGOLI__": "img/ai/bg-singoli.webp",
    "__BG_ONLINE__": "img/ai/bg-online.webp",
    "__BG_TUTOR__": "img/ai/bg-tutor.webp",
    "__BG_TERRITORIO__": "img/ai/bg-territorio.webp",
    "__GLOBE_POSTER__": "img/ai/globe.webp",
    "__GLOBE_VIDEO__": "img/ai/globe.mp4",
    "__HERO_POSTER__": "img/ai/hero-bg.webp",   # fotogramma fermo del video di sfondo della hero
    "__HERO_VIDEO__": "img/ai/hero-bg.mp4",     # b-roll studenti in biblioteca, loop di 4s
    "__PLAT_POSTER__": "img/ai/plat.webp",      # fotogramma fermo del video nello schermo del laptop
    "__PREMIO_POSTER__": "img/premio-poster.webp",   # fotogramma della premiazione
    "__PREMIO_VIDEO__": "img/premio-video.mp4",      # ripresa integrale 2:47 della premiazione
    "__CESD_VIDEO_1__": "img/cesd/cesd-video-1.mp4",   # incontro nella sala museo, 0:50
    "__CESD_VIDEO_2__": "img/cesd/cesd-video-2.mp4",   # proiezione e conferenza, 1:21
    "__VO_AFEIP_VIDEO__": "img/voce/afeip-20anni-video.mp4",    # convegno AFEIP 20 anni, 31 ottobre 2026, 0:15
    "__VO_AFEIP_VP__": "img/voce/afeip-20anni-video.webp",
    "__HON_DIPLOMA_VIDEO__": "img/voce/honoris-video-diploma.mp4",      # Di Carlo con il diploma, 0:05
    "__HON_DIPLOMA_VP__": "img/voce/honoris-video-diploma.webp",
    "__HON_CERIMONIA_VIDEO__": "img/voce/honoris-video-cerimonia.mp4",  # cerimonia, 0:40
    "__HON_CERIMONIA_VP__": "img/voce/honoris-video-cerimonia.webp",
    "__HON_CONSEGNE_VIDEO__": "img/voce/honoris-video-consegne.mp4",    # un'altra consegna, 0:08
    "__HON_CONSEGNE_VP__": "img/voce/honoris-video-consegne.webp",
    "__PLAT_VIDEO__": "img/ai/plat.mp4",        # b-roll studentessa al laptop, loop di 4s
    "__AULA_VIDEO_1__": "img/aula/lezione-demo-1.mp4",    # demo aula virtuale: Diritto costituzionale, lezione 1 (3:12)
    "__AULA_POSTER_1__": "img/aula/lezione-demo-1.webp",
    "__AULA_VIDEO_2__": "img/aula/lezione-demo-2.mp4",    # demo aula virtuale: Diritto commerciale, lezione 1 (2:48)
    "__AULA_POSTER_2__": "img/aula/lezione-demo-2.webp",
}

MIMES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
         ".webp": "image/webp", ".mp4": "video/mp4"}


def data_uri(path: pathlib.Path) -> str:
    mime = MIMES.get(path.suffix.lower(), "application/octet-stream")
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def main() -> None:
    parts = [(HERE / n).read_text(encoding="utf-8")
             for n in ("head.html", "content.html", "body.html", "script.html", "schema.html")]
    head, content, body, script, schema = parts

    for token, rel in IMAGES.items():
        p = HERE / rel
        if not p.exists():
            raise SystemExit(f"Immagine mancante: {p}")
        uri = data_uri(p)
        head = head.replace(token, uri)
        body = body.replace(token, uri)

    for token, rel in AI_ASSETS.items():
        p = HERE / rel
        if not p.exists():
            raise SystemExit(f"Asset mancante: {p}")
        uri = data_uri(p)
        content = content.replace(token, uri)
        body = body.replace(token, uri)

    # versione per Artifact (senza doctype/head/body: li aggiunge la piattaforma)
    FONTS = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
             '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
             'family=Sora:wght@300;400;600;700;800&amp;'
             'family=Outfit:wght@200;300;400;500;600;700;800;900&amp;display=swap">\n')
    OUT_ARTIFACT.write_text(FONTS + content + body + script, encoding="utf-8")

    # versione autonoma completa, con il blocco SEO e i dati strutturati
    OUT_FULL.write_text(
        '<!DOCTYPE html>\n<html lang="it">\n<head>\n'
        + head + content + schema
        + "</head>\n<body>\n" + body + script + "\n</body></html>\n",
        encoding="utf-8")

    kb = OUT_FULL.stat().st_size / 1024
    print(f"Fatto: {OUT_FULL}  ({kb:.0f} KB)")


if __name__ == "__main__":
    main()
