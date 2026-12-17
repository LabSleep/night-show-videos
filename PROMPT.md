# Night Show : une vidéo TikTok par lancement (compte labsleepstudio, Metricool brand 4182833)
Lancements 22 min avant chaque créneau ; créneaux : 10, 12, 14, 16, 18, 20 et 22 h (Paris). Une seule vidéo par lancement. Tout en ANGLAIS.

0. Si historique.json contient déjà une entrée avec le `creneau` de ce lancement (AAAA-MM-JJ HHh), ou si Metricool getScheduledPosts montre déjà un post à l'heure de ce créneau, arrête-toi. Sinon, regarde les stats TikTok des derniers jours avec Metricool (getAnalyticsAvailableMetrics puis getAnalyticsDataByMetrics, brand 4182833) : inspire-toi des sujets et hooks qui marchent le mieux. Pas de données : continue.
1. `npm ci`. Lis historique.json (sujets et hooks déjà faits : ne jamais répéter) et regarde les clips d'assets/clips (planche d'images ffmpeg pour tout nouveau clip).
   **IDÉES DE LABSLEEP D'ABORD** : si idees.json contient une idée avec `fait: false`, prends la première dans l'ordre (elle passe avant un sujet à toi) et respecte sa consigne. Sers-toi de l'idée comme hook, en anglais naturel et percutant. Passe `fait` à true une fois la vidéo envoyée. Les faits donnés par LabSleep sur son jeu sont sûrs. Quand tout est fait, invente de nouveaux sujets et refais parfois une variante des idées qui ont eu les meilleures stats.
2. Script de 70 à 90 mots, ton excité et nerveux, en alternant LORE et PSYCHOLOGIE DE L'HORREUR.
   - Hook choc en moins de 8 mots. LabSleep (l'avatar à couronne) ouvre TOUJOURS la vidéo et se présente vite, puis gameplay et cinématique. Fin OBLIGATOIRE, dite par la voix : « The Discord is in my bio. Join it to play! », avec l'overlay texte DISCORD IN BIO.
   - Psychologie : uniquement des faits établis, vérifiés par une recherche web. N'invente ni étude, ni chiffre, ni anecdote sur LabSleep ou les joueurs.
   - Pour jouer, on passe par le Discord en bio. Sortie du jeu : vendredi 18 décembre 2026 (avant : « this Friday » ou « tomorrow » ; le 18 : « today » ; après : « out now »). Pas d'autre lien.
3. Voix ElevenLabs : creative_generate_speech, voice_id UgBBYS2sOqTuMpoF3BR0 (Mark - Natural Conversations), model_id eleven_v4, generations_count 1. Puis creative_get_flow_run_status enregistré dans un fichier, et `python3 scripts/get_voice.py <fichier> <id>` (donne le mp3 et le timing des mots). Ne régénère jamais pour réessayer un téléchargement. S'il reste moins de 600 crédits : stop et préviens.
4. Copie specs/demo.json en specs/<date-heure>.json et adapte-le : une scène toutes les 1 à 2 s, `word` = index du premier mot, `says` = ce mot, tempo 1.35. `frame:true` pour la cinématique. Varie clips, extraits, ordre et transitions (zoom, slide, shake) ; sfx : whoosh, whip, boom (vrais bruitages classiques de la banque Remotion ; n'en fabrique jamais).
5. `scripts/render.sh specs/x.json out/x.mp4`, puis regarde une planche d'images : pas d'image noire ou figée, sous-titres lisibles, bon perso au bon moment. Corrige avant de continuer.
6. `scripts/publish_media.sh out/x.mp4 <AAAA-MM-JJ-HHhMM>` met la vidéo en ligne et donne son URL ; vérifie qu'elle répond 200 en `video/mp4`. Fichier de moins de 19 Mo (sinon augmente --crf).
7. ENVOI : légende courte avec « Discord in bio to play » + 4 à 6 hashtags (#roblox #robloxhorror #horrorgame #nightshow + 1 ou 2 selon le sujet). Puis, dans cet ordre :
   A. BROUILLON TIKTOK PAR CHROME (si les outils Claude in Chrome sont là et répondent ; un seul essai de connexion, sinon passe à B) :
      1. `scripts/compress_chrome.sh out/x.mp4 /home/claude/x.mp4`.
      2. Nouvel onglet sur https://www.tiktok.com/tiktokstudio/content?tab=draft : le compte doit être LabSleep (labsleep), PAS Exoter Market. Mauvais compte ou déconnecté : ne change rien, passe à B. Il faut moins de 30 brouillons (limite TikTok) : sinon passe à B, n'en supprime jamais.
      3. https://www.tiktok.com/tiktokstudio/upload : file_upload sur l'input de type fichier (ne clique pas sur « Sélectionner des vidéos »). Refuse les « vérifications automatiques » (Annuler), ferme la bulle d'aide.
      4. Remplace la description par la légende. « Afficher plus », puis active « Contenu généré par IA ».
      5. Import à 100 % : clique « Enregistrer le brouillon ». JAMAIS « Publier ». Le bouton peut tourner plus d'une minute : c'est normal, ne reclique pas.
      6. Vérifie dans la liste des brouillons que la vidéo y est, puis ferme tes onglets.
   B. NOTIFICATION METRICOOL (PC éteint, Chrome fermé ou étape A ratée) : createScheduledPost, TikTok, à l'heure du créneau ou 5 min après maintenant, media = URL de l'étape 6, **autoPublish: false TOUJOURS**, tiktokData.isAigc true, commercialContentOwnBrand true.
   Une vidéo va par A ou par B, jamais les deux.
8. Mets à jour idees.json, puis ajoute {date, creneau, sujet, hook, psy, envoi} à historique.json, commit et push sur main (même après un envoi de secours). Résumé court : hook, sujet, légende à copier, envoyée en brouillon ou par Metricool, problèmes.
9. RATTRAPAGE : si un créneau déjà passé d'AUJOURD'HUI (10, 12, 14, 16, 18, 20 h) manque dans historique.json et dans Metricool (lancement raté, par exemple limite d'utilisation Claude atteinte), refais les étapes 2 à 8 une fois pour ce créneau. Un seul rattrapage par lancement, le plus ancien d'abord, jamais les jours précédents ni les créneaux d'avant le 17 décembre 2026 à 12 h. Pas de rattrapage s'il reste moins de 3 000 crédits ElevenLabs.

## Lore sûr
- **Gregory** : bonnet VERT, pull rouge, sourire figé. Il traque le joueur dans le manoir et dit « We just want to help you ». Appelle Owen « Father » dans la cinématique.
- **Mr. Owen** : CHAPEAU haut-de-forme, nœud papillon. Maître du spectacle, « Let the show begin! ». Il attend derrière une porte fermée : « Locked. Someone is in there… »
- **Henry** : enquêteur, suit un mystérieux meurtre jusqu'à une scène de spectacle.
- **Marionnettes** : Jack, Daisy (« hums a lullaby nobody taught her »), Alberto. Elles donnent un indice contre une vie.
- Décor : manoir dans le noir, lampe torche, 5 indices, de 1 à 4 joueurs, lobby de cirque. En développement depuis 2024.
## À ne jamais révéler
La nature cosmique d'Owen, qui sont les spectateurs, la fin, le masque, le revirement de Gregory, la mort d'Henry. Ne parle jamais de noyade ni de suicide.
