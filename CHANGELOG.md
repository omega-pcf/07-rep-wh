# Changelog

## [0.6.0](https://github.com/omega-pcf/07-rep-wh/compare/v0.5.0...v0.6.0) (2026-12-23)

### Features

* **figures:** skip regeneration while the freshness stamp matches ([13546b4](https://github.com/omega-pcf/07-rep-wh/commit/13546b48cdc2e8b74ddedf1e68f95ab773ebe79f))
* **paper:** add the MSC 2020 classification ([edd03a0](https://github.com/omega-pcf/07-rep-wh/commit/edd03a0d0ee09c3bb0591817aa0c95f9946a5167))

### Bug Fixes

* **tests:** reseed the declared release date for v0.5.0 ([fd7ad7b](https://github.com/omega-pcf/07-rep-wh/commit/fd7ad7be120c0e51ff4cca938fba0a741d56a932))

## [0.5.0](https://github.com/omega-pcf/07-rep-wh/compare/v0.4.0...v0.5.0) (2026-12-22)

### Features

* **build:** propagate F4+F5 (multi-artifact build) and the merged ∞ citation emitter ([cdeb246](https://github.com/omega-pcf/07-rep-wh/commit/cdeb246afd0482da27c8ba3a49d012330705bbd7))
* **citation:** word the CFF message for both audiences, skip verify:py without tests/ ([79d7684](https://github.com/omega-pcf/07-rep-wh/commit/79d7684e6300f1fa8532be8c38b04e9a450d675d))
* **claims:** count the Spanish statement kinds (SPEC-001 §2) ([135b059](https://github.com/omega-pcf/07-rep-wh/commit/135b059b829c7484fbda79101e418253e1511d68))
* **claims:** emit omega-pcf/claims@1 from our own sources (SPEC-002 §7) ([25fc68c](https://github.com/omega-pcf/07-rep-wh/commit/25fc68cf3e08cdbd1f7874fb4aca748629ed38ad))
* **deposit:** versioned Dataverse records with an explicit subject (SPEC-006 §10.6) ([69ce243](https://github.com/omega-pcf/07-rep-wh/commit/69ce243dddc3f26737909e91e122c374309bacb1))
* **metadata:** emit the preprint preferred-citation (R1, DEC-002 Q5) ([6679799](https://github.com/omega-pcf/07-rep-wh/commit/66797997b71f9c5edc0f6b3d322d977d08ac0c9b))
* **paper:** land the principal author's round ([f0b5e93](https://github.com/omega-pcf/07-rep-wh/commit/f0b5e9316bb600ff13e898d8987f534de1edfad2))

### Bug Fixes

* **build:** fail fast on a missing Docker client; byte-identity asserts by digest ([2d3422d](https://github.com/omega-pcf/07-rep-wh/commit/2d3422d8c4b4ed792be0f12327f97b761e25a8d5))
* **citation:** apply the MATERIAL registry fixes (CIT-002, triage 2026-12-21) ([d6d1459](https://github.com/omega-pcf/07-rep-wh/commit/d6d145927183df4fc097305055e26b3afc05a8f6))
* **citation:** carry the registry verification gate and its evidence ([15b27d5](https://github.com/omega-pcf/07-rep-wh/commit/15b27d5490a865361e820f5d7b7ba3fe072835a0))
* **citations:** carry free-text payload verbatim into the .bib (08 68f2e07) ([2231c67](https://github.com/omega-pcf/07-rep-wh/commit/2231c672ad8761f56f67f5c7755a1061cc2dc4ec))
* **citations:** keep biblatex's protective brace group on literal-list fields ([21a4e37](https://github.com/omega-pcf/07-rep-wh/commit/21a4e37cc4408fda3db816cdc3b433f151838641))
* **metadata:** print the page-1 Received only while metadata.receivedDate is non-blank ([897fbef](https://github.com/omega-pcf/07-rep-wh/commit/897fbefa6005340f8075d93d42946b88837f5250))
* **metadata:** propagate DEC-002 (08 eb52c9d..36de36b) ([d4f24e4](https://github.com/omega-pcf/07-rep-wh/commit/d4f24e47884bf2c90ca726671afa8f935fbaca69))
* **metadata:** sync the abstract to the manuscript's twelve works ([660793c](https://github.com/omega-pcf/07-rep-wh/commit/660793c97e28b5503d51aff140bf8ddbf8f12744))
* **witness:** port the census span exclusion and refresh the manifest sha ([eb69daa](https://github.com/omega-pcf/07-rep-wh/commit/eb69daafea71425d50078f959c64cc167ddf7073))

## [0.4.0](https://github.com/omega-pcf/07-rep-wh/compare/v0.3.2...v0.4.0) (2026-12-10)

### Features

* **deposit:** add the Figshare mirror dataplane (SPEC-006 phase 2) ([0d3dd9e](https://github.com/omega-pcf/07-rep-wh/commit/0d3dd9e0c3fa3a4587ef6e2c54a60387d463e638))
* **deposit:** source the Dataverse contact email from package.json ([3e667bb](https://github.com/omega-pcf/07-rep-wh/commit/3e667bba9c133177e60fb2968b962479885f1b11))

### Bug Fixes

* **deposit:** pin the live catalog hosts in the test ([7d9d677](https://github.com/omega-pcf/07-rep-wh/commit/7d9d677c959c81bfa4c49c17caca3460b0ace899))
* **deposit:** point Harvard at omega-pcf and Recherche at its entrepot host ([a829119](https://github.com/omega-pcf/07-rep-wh/commit/a829119be2295ccd48554316f89456a56a4a6ead))
* **deposit:** read the Dataverse upload response in its real shape ([2d2967d](https://github.com/omega-pcf/07-rep-wh/commit/2d2967d33738b60350816c29058b0d51c8d7ffda))
* **deposit:** tolerate gated Dataverse endpoints instead of failing ([cc90e01](https://github.com/omega-pcf/07-rep-wh/commit/cc90e012b40d2edcb12fe89b388c3efb2eb3ff70))
* **release:** guard the pyproject bump and relock uv.lock ([5afb988](https://github.com/omega-pcf/07-rep-wh/commit/5afb9884ab6f2a0f8b17ca27baabc657fdb7d48a))

## [0.3.2](https://github.com/omega-pcf/07-rep-wh/compare/v0.3.1...v0.3.2) (2026-12-08)

### Bug Fixes

* **title:** break the subtitle at phrase boundaries ([0241a76](https://github.com/omega-pcf/07-rep-wh/commit/0241a76ab3bb41d90f9adbbd0ded1f28adcabc0e))

## [0.3.1](https://github.com/omega-pcf/07-rep-wh/compare/v0.3.0...v0.3.1) (2026-12-07)

### Bug Fixes

* **manifest:** validate the exclusion registry and name the whole family ([8d42b45](https://github.com/omega-pcf/07-rep-wh/commit/8d42b450e7c799bb635965dba6234d64359bb0a6))

## [0.3.0](https://github.com/omega-pcf/07-rep-wh/compare/v0.2.0...v0.3.0) (2026-12-07)

### Features

* **frontmatter:** print the Zenodo concept DOI on page 1 ([1506eda](https://github.com/omega-pcf/07-rep-wh/commit/1506eda90914f993a3ac89fcc67ec57f2bd37129))

### Bug Fixes

* **counts:** drop the suite sentence from the counts generator ([df61f44](https://github.com/omega-pcf/07-rep-wh/commit/df61f447e8fd5388c259d625be90d0025227739b))
* **identity:** put the authors in the order the manuscript declares ([bdfa216](https://github.com/omega-pcf/07-rep-wh/commit/bdfa216c6aa7feba54f80c63f90ccf9a8e8fde98))
* **identity:** record the concept DOI of the deposit ([d270f6d](https://github.com/omega-pcf/07-rep-wh/commit/d270f6ded03a4f64229ed9c8502b101f9708313e))

## 0.2.0 (2026-12-07)

### Features

* **citations:** add the 179 manuscript references ([7e8e260](https://github.com/omega-pcf/07-rep-wh/commit/7e8e260f2ba39cd05c1c62c69c6afac6b915e26f))
* **dataplane:** adopt the one-way data model (SPEC-006 phase 0) ([9599e98](https://github.com/omega-pcf/07-rep-wh/commit/9599e98ac55cc7ec09c70d17f44cf499d0245353))
* **figures:** carry the two work-9 figures from 05-kk-golden-throat ([4866142](https://github.com/omega-pcf/07-rep-wh/commit/486614251b1744c0b877649e119b5b42070c7ec7))
* **figures:** source the anamorphosis plate from the cited page ([9b87236](https://github.com/omega-pcf/07-rep-wh/commit/9b87236ea0498e8289778f8d5c42bd010ae89f5d))
* **figures:** wire the round's generators into the figure pipeline ([64e2805](https://github.com/omega-pcf/07-rep-wh/commit/64e2805a58c511ad4f70513aede501f3cc226bd4))
* **pipeline:** set repository identity for 07-rep-wh ([bea67a8](https://github.com/omega-pcf/07-rep-wh/commit/bea67a8e6d30a8a69b5d2ba5812532101805e1c9))

### Bug Fixes

* **citation:** add and restore the seven DOIs of the gap check ([ad35ea1](https://github.com/omega-pcf/07-rep-wh/commit/ad35ea1357669fcd36b705085ce6547383e507f4))
* **citation:** add the Lex Fridman record the retargeted citation needs ([949085d](https://github.com/omega-pcf/07-rep-wh/commit/949085d7dbddcb9dfc29bcc54e3387af17d4c883))
* **citation:** add the ten DOIs the authority pass found, restore manin2008's ([c523120](https://github.com/omega-pcf/07-rep-wh/commit/c5231209ce20ed4260880705d1d7aa2eb874c19e))
* **citation:** settle the two DOI conflicts with the register ([f7552a1](https://github.com/omega-pcf/07-rep-wh/commit/f7552a17c31a63e08e9c23fe16311b5c324a0f89))
* **figures:** replace the figure assets with the delivered ones ([3914383](https://github.com/omega-pcf/07-rep-wh/commit/3914383e2f6d48f46670dd8f904392e7462afa22))
* **float:** pull the background figure inside the bottom margin ([859c51a](https://github.com/omega-pcf/07-rep-wh/commit/859c51aa7a5c21ed089699a5699a1f50287a3210))
* **frontmatter:** restore the four author emails and drop the stray period ([9ce9c3a](https://github.com/omega-pcf/07-rep-wh/commit/9ce9c3a3c3758c95fa77b1f23d8745e385485a13))
* **frontmatter:** set the page-1 date line and the keyword line ([1634d4d](https://github.com/omega-pcf/07-rep-wh/commit/1634d4d2a1cf87aedb3625ed7704ede761aa71a4))
* **paper:** split the Penrose attribution between the lecture and the podcast ([5c67fe8](https://github.com/omega-pcf/07-rep-wh/commit/5c67fe818143a48eedec336c3f7b6db35b918b38)), closes [#85](https://github.com/omega-pcf/07-rep-wh/issues/85)
