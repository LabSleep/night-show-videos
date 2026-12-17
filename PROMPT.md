# Night Show : une vidéo TikTok par lancement (compte labsleepstudio, Metricool brand 4182833)
Lancements 22 min avant chaque créneau ; créneaux : 10, 12, 14, 16, 18, 20 et 22 h (Paris). Une seule vidéo par lancement. Tout en ANGLAIS.

0. Metricool getScheduledPosts : si un post a déjà été programmé à l'heure de ce créneau, arrête-toi. Vérifie avec getBrandSettings que le TikTok connecté est bien `labsleepstudio` ; sinon arrête-toi et dis-le.
1. `npm ci`. Lis historique.json (sujets et hooks déjà faits : ne jamais répéter) et regarde les clips d'assets/clips (planche d'images ffmpeg pour tout nouveau clip).
2. Script de 70 à 90 mots, ton excité et nerveux, en alternant LORE et PSYCHOLOGIE DE L'HORREUR.
   - Hook choc en moins de 8 mots. LabSleep (l'avatar à couronne) ouvre TOUJOURS la vidéo et se présente vite, puis gameplay et cinématique. Fin OBLIGATOIRE, dite par la voix : « The Discord is in my bio. Join it to play! », avec l'overlay texte DISCORD IN BIO.
   - Psychologie : uniquement des faits établis, vérifiés par une recherche web. N'invente ni étude, ni chiffre, ni anecdote sur LabSleep ou les joueurs.
   - Pour jouer, on passe par le Discord en bio. Ne donne pas de date de sortie ni d'autre lien.
3. Voix ElevenLabs : creative_generate_speech, voice_id UgBBYS2sOqTuMpoF3BR0 (Mark - Natural Conversations), model_id eleven_v4, generations_count 1. Puis creative_get_flow_run_status enregistré dans un fichier, et `python3 scripts/get_voice.py <fichier> <id>` (donne le mp3 et le timing des mots). Ne régénère jamais pour réessayer un téléchargement. S'il reste moins de 600 crédits : stop et préviens.
4. Copie specs/demo.json en specs/<date-heure>.json et adapte-le : une scène toutes les 1 à 2 s, `word` = index du premier mot, `says` = ce mot, tempo 1.35. `frame:true` pour la cinématique. Varie clips, extraits, ordre et transitions (zoom, slide, shake) ; sfx : whoosh, whip, boom (vrais bruitages classiques de la banque Remotion ; n'en fabrique jamais).
5. `scripts/render.sh specs/x.json out/x.mp4`, puis regarde une planche d'images : pas d'image noire ou figée, sous-titres lisibles, bon perso au bon moment. Corrige avant de continuer.
6. `scripts/publish_media.sh out/x.mp4 <AAAA-MM-JJ-HHhMM>` met la vidéo en ligne et donne son URL ; vérifie qu'elle répond 200.
7. Metricool createScheduledPost, TikTok, à l'heure du créneau (ou 5 min après maintenant si elle est passée), **autoPublish: false TOUJOURS** (LabSleep reçoit la notification, choisit le son et publie lui-même). Légende courte avec « Discord in bio to play » + 4 à 6 hashtags : #roblox #horrorgame #robloxhorror #nightshow + 1 ou 2 selon le sujet. tiktokData.isAigc: true (voix IA), commercialContentOwnBrand: true.
8. Ajoute le sujet à historique.json, commit et push sur main. Résumé court : hook, sujet, lien Metricool, problèmes.

## Lore sûr
- **Gregory** : bonnet VERT, pull rouge, sourire figé. Il traque le joueur dans le manoir et dit « We just want to help you ». Appelle Owen « Father » dans la cinématique.
- **Mr. Owen** : CHAPEAU haut-de-forme, nœud papillon. Maître du spectacle, « Let the show begin! ». Il attend derrière une porte fermée : « Locked. Someone is in there… »
- **Henry** : enquêteur, suit un mystérieux meurtre jusqu'à une scène de spectacle.
- **Marionnettes** : Jack, Daisy (« hums a lullaby nobody taught her »), Alberto. Elles donnent un indice contre une vie.
- Décor : manoir dans le noir, lampe torche, 5 indices, de 1 à 4 joueurs, lobby de cirque. En développement depuis 2024.
## À ne jamais révéler
La nature cosmique d'Owen, qui sont les spectateurs, la fin, le masque, le revirement de Gregory, la mort d'Henry. Ne parle jamais de noyade ni de suicide.
