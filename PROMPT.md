# Night Show : une vidéo TikTok par lancement (compte labsleepstudio, Metricool brand 4182833)
Lancements 22 min avant chaque créneau ; créneaux : 10, 12, 14, 16, 18, 20 et 22 h (Paris). Une seule vidéo par lancement. Tout en ANGLAIS.

0. Si historique.json contient déjà une entrée avec le `creneau` de ce lancement (AAAA-MM-JJ HHh), ou si Metricool getScheduledPosts montre déjà un post à l'heure de ce créneau, arrête-toi. Sinon, regarde les stats TikTok des derniers jours avec Metricool (getAnalyticsAvailableMetrics puis getAnalyticsDataByMetrics, brand 4182833) : inspire-toi des sujets et hooks qui marchent le mieux. Pas de données : continue.
1. `npm ci`. Lis historique.json (sujets et hooks déjà faits : ne jamais répéter) et regarde les clips d'assets/clips (planche d'images ffmpeg pour tout nouveau clip).
   **ROTATION DES CLIPS** : lance `python3 scripts/clip_usage.py`. Il liste, pour chaque clip, les passages LIBRES (pas utilisés par les 2 dernières vidéos). Construis le montage en priorité avec ces passages. `render.sh` REFUSE un montage qui reprend plus de 35 % des passages de la vidéo précédente (ou 65 % des 2 précédentes), ou qui utilise moins de 4 clips différents : change alors les clips et les `from`, ne contourne jamais ce contrôle. Change aussi l'ORDRE des plans et les transitions d'une vidéo à l'autre (ne recopie jamais le spec précédent).
   **IDÉES DE LABSLEEP D'ABORD** : si idees.json contient une idée avec `fait: false`, prends la première dans l'ordre (elle passe avant un sujet à toi) et respecte sa consigne. Sers-toi de l'idée comme hook, en anglais naturel et percutant. Passe `fait` à true une fois la vidéo envoyée. Les faits donnés par LabSleep sur son jeu sont sûrs. Quand tout est fait, invente de nouveaux sujets et refais parfois une variante des idées qui ont eu les meilleures stats.
2. Script de 50 à 70 mots (vidéo de 18 à 28 s : moins de 30 s, c'est mieux), ton POSÉ et tendu (voix basse, pas surexcitée, pas de points d'exclamation à chaque phrase), en alternant LORE et PSYCHOLOGIE DE L'HORREUR.
   - Hook en moins de 8 mots. La vidéo s'ouvre sur un VRAI plan de jeu qui illustre le hook (gameplay, cinématique, énigme), jamais sur l'avatar qui parle. Les clips de l'avatar à couronne (ZommPersonnageParleZoomer, PersonnageQuiParleClip) : au plus UN plan court par vidéo, jamais dans les 3 premières secondes, et aucun dans une vidéo sur deux. Pas de « I'm LabSleep and my Roblox horror game… » à chaque vidéo : se présenter seulement si le sujet le demande. Fin OBLIGATOIRE, dite par la voix : « The Discord is in my bio. Join it to play! », avec l'overlay texte DISCORD IN BIO.
   - Psychologie : uniquement des faits établis, vérifiés par une recherche web. N'invente ni étude, ni chiffre, ni anecdote sur LabSleep ou les joueurs.
   - Pour jouer, on passe par le Discord en bio. Sortie du jeu : vendredi 18 décembre 2026 (avant : « this Friday » ou « tomorrow » ; le 18 : « today » ; après : « out now »). Pas d'autre lien.
3. Voix ElevenLabs : creative_generate_speech, voice_id UgBBYS2sOqTuMpoF3BR0 (Mark - Natural Conversations), model_id eleven_v4, generations_count 1. Commence le prompt par la balise `[calm, low, slightly tense]` (voix moins dynamique, demandée par LabSleep). Puis creative_get_flow_run_status enregistré dans un fichier, et `python3 scripts/get_voice.py <fichier> <id>` (donne le mp3 et le timing des mots). Ne régénère jamais pour réessayer un téléchargement. S'il reste moins de 600 crédits : stop et préviens.
4. Copie specs/demo.json en specs/<date-heure>.json et adapte-le : une scène toutes les 1 à 2 s, `word` = index du premier mot, `says` = ce mot, tempo 1.2, maxGap 0.16. `frame:true` pour la cinématique. sfx : whoosh, whip, boom ou none (vrais bruitages classiques de la banque Remotion ; n'en fabrique jamais).
   **EFFETS ET SUPERPOSITIONS (obligatoire, montage dynamique)** ; les sous-titres gardent TOUJOURS le même style (blanc à contour noir, un mot à la fois) :
   - `transition` : zoom, zoomout, slide, whip, drop, spin, iris, shake, flash, glitch. Au moins 5 transitions différentes par vidéo, jamais la même deux fois de suite.
   - `grade` par scène : red, cold, green, mono, warm (au moins 3 scènes). `flip: true` retourne le plan en miroir (pour réutiliser un passage sans qu'il se voie) ; jamais sur un plan où on lit du texte (pancarte LabSleep de l'avatar, logo, fenêtre de mot de passe). `speed` < 1 pour un ralenti.
   - `pip` : {clip, from, pos: tr|tl|br|bl, grade?, flip?} incruste un 2e clip dans un cadre blanc (au moins 2 par vidéo).
   - `split` : {clip, from, x?} écran coupé, 2e clip en bas (au moins 1 par vidéo).
   - overlays images : `anim` pop|slide|drop|spin|shake, `left` (px) pour le placer sur le côté, `rot` (degrés), `round` ; au moins 4 images par vidéo (GameLogo, GameLogo2, JackIcon, ShopIcon, Sneak2, Banner2, ImageBannerGame, RobloxLogo, StudioLogo). Effets : {"fx":"flash"} et {"fx":"redpulse"} (vignette rouge qui bat) aux moments forts.
   - Exemple complet : specs/demo.json.
5. `scripts/render.sh specs/x.json out/x.mp4`, puis regarde une planche d'images : pas d'image noire ou figée, sous-titres lisibles, bon perso au bon moment. Corrige avant de continuer.
6. `scripts/publish_media.sh out/x.mp4 <AAAA-MM-JJ-HHhMM>` met la vidéo en ligne et donne son URL ; vérifie qu'elle répond 200 en `video/mp4`. Fichier de moins de 19 Mo (sinon augmente --crf).
7. ENVOI : légende courte avec « Discord in bio to play » + 4 à 6 hashtags (#roblox #robloxhorror #horrorgame #nightshow + 1 ou 2 selon le sujet).
   NOTIFICATION METRICOOL UNIQUEMENT (LabSleep finit ses vidéos sur son TÉLÉPHONE ; les brouillons faits sur PC n'y apparaissent pas, donc pas de Chrome ni d'IFTTT) : createScheduledPost, TikTok, à l'heure du créneau ou 5 min après maintenant si elle est passée, media = URL de l'étape 6, text = légende, **autoPublish: false TOUJOURS**, tiktokData.isAigc true, commercialContentOwnBrand true.
8. Mets à jour idees.json, puis ajoute {date, creneau, sujet, hook, psy, envoi} à historique.json, commit et push sur main (même après un envoi de secours). Résumé court : hook, sujet, légende à copier, heure de la notification, problèmes.
9. RATTRAPAGE : si un créneau déjà passé d'AUJOURD'HUI (10, 12, 14, 16, 18, 20 h) manque dans historique.json et dans Metricool (lancement raté, par exemple limite d'utilisation Claude atteinte), refais les étapes 2 à 8 une fois pour ce créneau. Un seul rattrapage par lancement, le plus ancien d'abord, jamais les jours précédents ni les créneaux d'avant le 17 décembre 2026 à 12 h. Pas de rattrapage s'il reste moins de 3 000 crédits ElevenLabs.

## Vrais sujets, pas de remplissage (demande de LabSleep)
- Chaque vidéo traite UN sujet concret et précis, qu'on peut montrer à l'écran : une mécanique expliquée, une astuce réelle, une étape du développement, une énigme, un moment de partie. Le spectateur doit apprendre quelque chose de vrai sur le jeu.
- Interdit : les formules creuses de pub (« craziest », « insane », « you won't believe », « the scariest game ever », « this will haunt you »), les listes de mots-clés (« A dark mansion. Five clues. Puppets… »), et le même résumé du jeu dans chaque vidéo.
- Chaque phrase dit un fait ou montre quelque chose. Une phrase qui pourrait décrire n'importe quel jeu d'horreur est à supprimer.

## Diversité des sujets (demande de LabSleep)
- INTERDIT : réciter les répliques des monstres (« We just want to help you », « Let the show begin! », « Locked. Someone is in there… », « Father », la berceuse de Daisy…). Elles ont été trop utilisées. Exception : une idée de LabSleep qui la demande.
- Ne refais pas un teaser « Gregory / Owen / porte fermée ». Un personnage ne peut être le sujet principal que s'il ne l'a pas été dans les 3 dernières vidéos de historique.json ; ne cite pas plus d'un personnage par vidéo.
- DEUX FORMATS SEULEMENT (choix de LabSleep), en alternance :
  1. **Devlog / coulisses** : comment un élément du jeu a été fait (un monstre, une salle, une énigme, un script, un bug corrigé), raconté par LabSleep à la 1re personne. N'utilise QUE des faits donnés par LabSleep (idees.json, Lore sûr, notes « devlog » qu'il ajoute) : n'invente jamais une anecdote de développement, un chiffre ou une difficulté. Sans fait de devlog disponible, fais le format 2.
  2. **Gameplay commenté** : un vrai moment de partie décrit tel qu'on le voit dans le clip choisi (regarde la planche d'images) : ce que fait le joueur, ce qu'il cherche, ce qui se passe ensuite. Le texte suit les images plan par plan ; ne décris rien qui n'est pas à l'écran.
- Jamais deux vidéos de suite sur le même moment de jeu ou le même élément.

## Lore sûr
- **Gregory** : bonnet VERT, pull rouge, sourire figé. Il traque le joueur dans le manoir et dit « We just want to help you ». Appelle Owen « Father » dans la cinématique.
- **Mr. Owen** : CHAPEAU haut-de-forme, nœud papillon. Maître du spectacle, « Let the show begin! ». Il attend derrière une porte fermée : « Locked. Someone is in there… »
- **Henry** : enquêteur, suit un mystérieux meurtre jusqu'à une scène de spectacle.
- **Marionnettes** : Jack, Daisy (« hums a lullaby nobody taught her »), Alberto. Elles donnent un indice contre une vie.
- Décor : manoir dans le noir, lampe torche, 5 indices, de 1 à 4 joueurs, lobby de cirque. En développement depuis 2024.
## À ne jamais révéler
La nature cosmique d'Owen, qui sont les spectateurs, la fin, le masque, le revirement de Gregory, la mort d'Henry. Ne parle jamais de noyade ni de suicide.
