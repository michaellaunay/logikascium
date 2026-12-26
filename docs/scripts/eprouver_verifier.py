#!/usr/bin/env python3
"""Eprouve le verificateur : il doit refuser une specification faussee.

    python3 scripts/eprouver_verifier.py [langue]        (ou : make eprouver)

Un controle qui ne refuse rien ne prouve rien. Ce programme copie docs/ dans un
dossier provisoire, y fausse une chose a la fois, lance le verificateur de la
copie, le controle des ordres de passage, celui des deux langues ou le
programme qui garde les empreintes du journal, et s'assure qu'il sort en erreur
en nommant la faute. La copie intacte, elle, doit passer les trois premiers.
Vingt-huit retouches que rien n'interdit doivent passer aussi : un controle qui
refuserait tout ne prouverait rien non plus.

Les deux cent deux specifications faussees :

1. la ligne de l'essai T1 est ecrite deux fois dans la recette ;
2. l'essai R02 est rattache au scenario 1 ;
3. la recette n'a plus aucune ligne d'essai ;
4. un essai est cite dans deux lots ;
5. un essai n'est cite dans aucun lot ;
6. un lot cite un essai qui n'est pas dans la recette ;
7. un fichier cite une hypothese qui n'existe pas ;
8. le tableau des lots n'a plus de colonne d'essais lisible ;
9. un fichier contient une suite de caracteres reservee a l'outil de l'hebergeur ;
10. l'index des fiches QQOQCP annonce, pour la fiche 01, un point repris de trop ;
11. un essai R24 est ajoute a la recette et a un lot, sans scenario 24 ;
12. la ligne de l'essai T26 garde son numero et perd tout le reste ;
13. dans l'index des fiches QQOQCP, le libelle 11 mene a la fiche 14 ;
14. la ligne de l'essai T26 est ecrite deux fois, la seconde avec deux espaces
    autour de son numero ;
15. la ligne de l'hypothese H02 est ecrite deux fois, de la meme facon ;
16. une ligne de lot ecrite autrement (elle commence par deux espaces) cite un
    essai qu'un autre lot cite deja : c'est la lecture de la ligne qui est
    eprouvee ici, pas le lot de trop, que le cas 21 eprouve ;
17. une fiche QQOQCP porte le numero 24, sans scenario 24 ;
18. l'hypothese H02 garde son numero et perd son texte ;
19. la ligne de l'essai T34 est separee de son tableau par une ligne vide, et
    reduite a deux cellules ;
20. la ligne de l'essai R01 est ecrite une seconde fois sous le nom R1, et R1
    est cite par un lot ;
21. l'essai T34 quitte son lot pour un lot 10, que rien d'autre ne connait ;
22. dans le tableau des regles de la decision D04, deux libelles de regles sont
    echanges, sans toucher aux nombres ;
23. dans le meme tableau, les titres des deux dernieres colonnes sont echanges ;
24. dans le meme tableau, un nombre est change ;
25. dans le meme tableau, une ligne est retiree ;
26. la ligne de l'hypothese H02 est separee de son tableau par une ligne vide ;
27. dans le tableau d'ensemble des lots, les titres << Scenarios >> et
    << Essais >> sont echanges ;
28. dans l'index des fiches QQOQCP, les titres des deux colonnes de nombres
    sont echanges ;
29. l'essai R01 quitte le lot de son scenario pour le lot suivant ;
30. un lot n'a plus de demonstration ;
31. la decision D04 a deux fichiers ;
32. le scenario 12 a deux fichiers ;
33. la colonne << Quand >> de l'essai T34 ne nomme plus de lot ;
34. l'hypothese H02 est ecrite H2 ;
35. dans le tableau des regles de la decision D04, la ligne de tirets, sous les
    titres, est reduite a deux colonnes : rien ne s'affiche plus en tableau ;
36. de meme, dans la recette, sous les titres du tableau des essais T ;
37. l'en-tete de la decision D04 porte le numero 5 ;
38. l'en-tete du scenario 19 porte le numero 18 ;
39. la ligne de l'essai T35 est recopiee, son numero en gras ;
40. le lot 7 perd la description de ce qu'il livre, et garde ses essais ;
41. la deuxieme cellule de l'essai T35 ne contient plus qu'un commentaire HTML ;
42. sous les titres du tableau des hypotheses, la ligne de tirets a une colonne
    de trop ;
43. l'en-tete de la fiche QQOQCP 19 dit qu'elle est celle du scenario 18 ;
44. l'en-tete de la decision D04 n'a plus de numero ;
45. la ligne de l'essai T35 est recopiee, son numero ecrit comme un lien ;
46. la ligne de l'hypothese H02 est recopiee, son numero en gras ;
47. le lot 7 perd ses decisions ;
48. la deuxieme cellule de l'essai T35 est mise dans une balise qui la cache ;
49. la deuxieme cellule de l'essai T35 n'est plus qu'un lien sans texte ;
50. le titre de la decision D04 dit D05 ;
51. le titre que porte l'en-tete du scenario 19 dit 18 ;
52. l'en-tete de la decision D04 dit qu'elle est un scenario ;
53. la description du lot 7 n'est plus qu'une espace insecable ;
54. la demonstration du lot 7 n'est plus qu'un commentaire HTML ;
55. le tableau des regles de la decision D04 est mis dans un bloc de code : le
    lecteur n'y voit plus un tableau ;
56. la deuxieme cellule de l'essai T37 n'est plus qu'un lien defini a part,
    dont le texte est une espace ;
57. un lien qui porte un titre mene a un fichier qui n'existe pas ;
58. un fichier cite l'essai T999 ;
59. la decision D04 cite H0116 ;
60. la ligne de l'hypothese H11 porte le numero H011 ;
61. l'en-tete de la decision D06 donne deux numeros ;
62. l'en-tete de la decision D01 donne pour numero << true >> ;
63. l'en-tete de la decision D04 donne deux numeros ;
64. le tableau des essais T de la recette est mis dans un bloc de code ;
65. le meme tableau est mis en retrait de quatre espaces ;
66. un lien defini a part mene a un fichier qui n'existe pas ;
67. un lien dont la cible est entre chevrons mene a un fichier qui n'existe pas ;
68. un fichier cite l'essai T037 ;
69. l'en-tete de la fiche QQOQCP 01 donne pour scenario << true >> ;
70. l'en-tete du scenario 12 nomme deux fois le meme objet ;
71. le tableau des regles de la decision D04 est mis en retrait de quatre
    espaces ;
72. le tableau d'ensemble des lots est mis dans un bloc de code ;
73. la deuxieme cellule de l'essai T41 n'est plus qu'un lien sans texte, dont
    le titre contient des parentheses ;
74. au lot 7, l'essai T41 n'est plus nomme que dans la cible d'un lien, dont le
    texte dit T40 ;
75. la colonne << Quand >> de l'essai T41 ne nomme plus son lot que dans le
    titre d'un lien ;
76. la decision D06 est titree D04, sous un faux titre D06 ecrit dans un bloc
    de code ;
77. un lien dont la cible contient des parentheses mene a un fichier qui
    n'existe pas ;
78. un lien defini a part, la cible ecrite sur la ligne suivante, mene a un
    fichier qui n'existe pas ;
79. un fichier cite l'essai T999, l'un de ses chiffres ecrit par son code ;
80. dans le tableau des regles de la decision D04, une espace insecable precede
    la ligne de tirets : rien ne s'affiche plus en tableau ;
81. la meme, jugee par le controle des ordres de passage ;
82. dans le meme tableau, une espace insecable precede la premiere ligne de
    regle : le tableau s'affiche comme avant ;
83. le numero de l'essai T41 contient une espace sans chasse ;
84. analyse.md ne mene plus au scenario 13 par un lien : il n'en ecrit plus que
    le chemin, dans du code ;
85. au lot 7, le scenario 21 n'est plus nomme que dans le titre d'un lien ;
86. un fichier cite l'hypothese H199, l'un de ses chiffres ecrit par son code ;
87. dans la mise en place, un tableau est coupe de ses titres par une ligne
    vide ;
88. dans la mise en place, une ligne de tableau porte une cellule de plus que
    le tableau n'a de colonnes : le lecteur ne la voit pas ;
89. la decision D06 a deux titres de premier niveau : le premier dit D06, le
    second D04 ;
90. un lien n'a pas de cible ;
91. un lien est ecrit avec une espace dans sa cible : il ne s'affiche pas en
    lien, et ce qu'il visait n'existe pas ;
92. analyse.md ne mene plus au scenario 13 que par un lien defini a part, que
    rien n'emploie et que personne ne voit ;
93. la deuxieme cellule de l'essai T41 ne porte plus qu'une lettre d'une autre
    ecriture, qui ne s'affiche pas, ecrite par son code ;
94. un lien vise, dans un fichier qui existe, un titre qui n'y est pas ;
95. le numero du lot 7 est ecrit par un chiffre en exposant ;
96. le numero de l'essai T41 commence par une lettre cyrillique, que l'oeil ne
    distingue pas de la lettre latine ;
97. au lot 7, l'essai T41 est ecrit entre deux tildes : GitHub l'affiche barre,
    et le programme le compte encore ;
98. dans la recette, un passage est mis entre deux instructions que seul le
    lecteur de Markdown du site comprend : le site ne l'affiche plus ;
99. au lot 7, l'essai T42 n'est plus nomme que par le texte qui remplace une
    image : quand l'image s'affiche, personne ne le lit ;
100. dans la recette, le lot de l'essai T42 n'est plus nomme que de cette facon ;
101. un lien vise un titre du fichier des lots, son diese ecrit par son code :
     un navigateur y lit un nom de fichier, qui n'existe pas ;
102. un lien vers le fichier des lots est ecrit avec une barre finale, comme
     s'il menait a un dossier ;
103. une seconde ligne pour l'essai T42 est ecrite dans une citation ;
104. une puce commence par une case cochee, que GitHub dessine ;
105. le lot de l'essai T42 est ecrit dans une formule que GitHub compose, et qui
     n'affiche rien ;
106. le titre de la decision D06 dit D04, et ne porte plus son numero que dans le
     texte qui remplace une image ;
107. une seconde ligne pour l'essai T42 est ecrite dans une liste ;
108. un lien relatif pose une question au fichier qu'il vise ;
109. la colonne << Qui >> de l'essai T42 est ecrite en gras ;
110. au lot 7, l'essai T42 est ecrit comme un lien ;
111. le lot de l'essai T42 est ecrit en italique ;
112. l'hypothese H121 cite un autre nombre de configurations que celui que le
     controle des deux langues calcule ;
113. un lien vers le fichier des lots se termine par une barre et un point : un
     navigateur retire le point, et lit un dossier ;
114. un lien vers le meme fichier ecrit sa barre finale par son code : le depot
     y lit un separateur, un navigateur non ;
115. au lot 7, l'essai T43 est cite deux fois ;
116. une seconde ligne pour l'essai T43 est ecrite dans un paragraphe, sa
     premiere barre verticale par son code : elle s'affiche comme une ligne de
     tableau, et ne commence par une barre nulle part dans le fichier ;
117. une image a pour cible une page, et non un fichier d'image ;
118. l'hypothese H121 garde, a egalite, la copie anglaise ;
119. dans la justification de H121, le nombre de configurations est faux, et
     l'ancienne phrase, juste, est recopiee dans l'enonce ;
120. un lien vers le fichier des lots se termine par une barre et un point
     ecrit par son code ;
121. au lot 7, le scenario 21 est cite deux fois ;
122. une seconde ligne pour l'essai T43 est ecrite dans un paragraphe, sa
     premiere barre derriere une barre oblique inversee ;
123. l'essai T36 attend, a egalite, la copie anglaise, quand H121 garde la
     francaise ;
124. l'hypothese H121 cite un autre nombre de paires renommees que celui que le
     controle des deux langues calcule ;
125. dans le journal, deux mots sont retires d'une reponse du porteur du
     projet, dans une entree dont l'empreinte est gardee ;
126. la colonne << Tranche >> de l'hypothese H09 est videe : la reponse qui la
     tranche n'est plus citee par aucune hypothese ;
127. un lien ecrit deux barres obliques de suite dans son chemin : un
     navigateur y lit un segment vide, et arrive ailleurs que le depot ;
128. l'enonce de H121 garde la copie francaise << dans l'ancien modele >>, puis
     dit que desormais elle garde la copie anglaise ;
129. l'essai T36 attend la copie anglaise, et garde l'ancien resultat a la
     suite, dans la meme cellule ;
130. l'essai T36 attend la copie anglaise, et le resultat que H121 calcule
     n'est plus ecrit que parmi ses renvois ;
131. une entree est ajoutee au journal sans que son empreinte soit gardee ;
132. la derniere entree du journal est retiree, son empreinte restant gardee ;
133. la colonne << Tranche >> de H87 cite la reponse avec deux mots de plus
     qu'au journal ;
134. la colonne << Tranche >> de H87 ne commence plus par le jour de la reponse ;
135. la colonne << Tranche >> de H09 ne cite plus, de la reponse, que son
     premier mot : la condition que l'auteur y posait n'est plus citee ;
136. la colonne << Tranche >> de H15 commence par un jour qui n'existe pas ;
137. les colonnes << Tranche >> de H28 et de H35 sont echangees : chaque
     reponse est citee en entier, sous une autre hypothese ;
138. H121 garde la copie francaise << selon la regle abandonnee >>, puis, apres
     un deux-points, la copie anglaise ;
139. l'essai T36 garde la copie francaise << selon l'ancienne regle >>, puis dit
     l'inverse en liant les deux moities par << et >> ;
140. dans le fichier des empreintes, le numero de la premiere entree est ecrit
     avec un zero de trop ;
141. la premiere entree du journal se termine par deux espaces et une ligne
     vide de plus : son empreinte ne les compte pas ;
142. un titre qui ressemble a celui d'une entree, ecrit avec un tiret, est
     ajoute devant la premiere entree, avec un paragraphe ;
143. un paragraphe seul est ajoute au chapeau du journal, devant la premiere
     entree ;
144. une adresse est ecrite nue dans la recette : GitHub en fait un lien, que
     rien ne controle ;
145. un lien vise une partie d'un programme, dont aucun controle ne lit les
     titres ;
146. la cible d'un lien porte, par son code, un caractere nul : le verificateur
     s'arretait sur une erreur de Python, sans rien dire des autres fichiers ;
147. la premiere entree du journal est retouchee et sa ligne retiree du
     fichier des empreintes : le programme qui les garde comblait le trou ;
148. la meme, jugee par le verificateur ;
149. dans le fichier des empreintes, deux lignes sont echangees ;
150. la colonne << Tranche >> de H15 commence par un vrai jour, qui n'est pas
     celui de l'entree ou se lit la reponse ;
151. la colonne << Tranche >> de H87 cite la reponse sans ses derniers mots ;
152. la ligne << Fonde >> de la decision D05 ne cite plus l'hypothese H136, qui
     dit peser sur elle ;
153. la ligne << Fonde >> de la decision D11 cite une hypothese de plus, H02,
     qui ne dit pas peser sur elle ;
154. dans la seconde reponse que cite la colonne << Tranche >> de H91, une
     faute de frappe du porteur du projet est corrigee ;
155. la seconde reponse que cite H91 porte un numero que le journal n'a pas ;
156. la colonne << Tranche >> de H08 cite, a la suite de la sienne et en entier,
     une reponse que le journal donne a une question sur une autre hypothese ;
157. la seconde reponse que cite H16 est d'un autre jour que la premiere, et
     le jour qui la precedait est retire ;
158. le jour qui precede la seconde reponse de H16 est change en un autre ;
159. la colonne << Tranche >> de H08 cite, a la suite de la sienne et en entier,
     la reponse sur l'image corrigee, donnee a une question qui ne nomme aucune
     hypothese : rien ne disait qui devait la citer ;
160. de meme, celle de H40 cite la reponse sur la redaction du bandeau ;
161. dans la colonne << Tranche >> de H98, un << Oui >> cite devient << Non >>, ecrit
     sans espace apres le premier guillemet : la citation n'etait plus lue, et
     la reponse restait citee ailleurs ;
162. la seconde reponse que cite H91 est precedee d'un autre jour, ecrit en
     gras et suivi d'un point : ce jour-la n'etait pas lu ;
163. dans la colonne << Tranche >> de H78, la reponse a citer est remplacee par
     une autre, citee en entier ; d'autres hypotheses citent encore la premiere ;
164. dans le besoin, la question 25 est numerotee 24 : le lecteur l'affiche 25 ;
165. une adresse de courriel est ecrite nue dans le besoin : GitHub en fait un
     lien ;
166. dans H138, le texte du bandeau d'une copie dit qu'elle est toujours a jour ;
167. H121 reserve la copie francaise a l'ancienne regle, et donne ensuite la
     priorite a l'anglais sans redire << a egalite >> ;
168. une reponse de plus est consignee au journal et citee par une hypothese,
     sans la ligne qui dit quelles hypotheses la citent ;
169. la meme, avec une ligne qui nomme une hypothese de plus, qui ne la cite pas ;
170. dans le scenario 5, le texte du bandeau d'une copie verifiee est dit
     autrement que dans les tableaux du croquis 02 : la note y est << ecrite
     le >>, et non << creee le >> ;
171. dans le scenario 1, la partie en gras du bandeau porte, apres la date,
     d'autres mots ;
172. dans H107, la reponse Q31 est amenee par un jour dont le mois porte une
     majuscule, que le programme ne lisait pas ;
173. dans H122, le mot << journal >> de la citation de Q34 mene au besoin ;
174. H112 prete a la reponse Q32, amenee par << Selon la reponse >>, des mots
     que le journal ne porte pas ;
175. dans H138, le texte du bandeau est mis en gras par des traits de
     soulignement, et dit la copie toujours a jour ;
176. dans le scenario 1, la fin du texte anglais suit la date francaise ;
177. dans le scenario 7, le texte d'arrivee remplace le texte d'echec : les
     deux existent au croquis 02, et c'est l'etat montre qui n'est plus le bon ;
178. au croquis 02, le texte anglais d'une copie masquee prete une
     approbation a l'auteur ;
179. un essai fait suivre le premier texte du bandeau des mots d'un lien : le
     croquis 02 n'en donne plus ;
180. le nom d'une image est ecrit entre deux deux-points, hors du code ;
181. au croquis 02, le tableau francais a deux lignes 4 et plus de ligne 4 bis ;
182. dans H107, la reponse Q31 est amenee par un jour ecrit en chiffres ;
183. la meme, par un jour ecrit l'annee en tete ;
184. la meme, par un jour sans annee ;
185. H112 prete a la reponse Q32 des mots qu'elle ne porte pas, la reponse
     etant nommee apres eux, entre parentheses ;
186. H112 prete des mots a une reponse que le journal ne porte pas ;
187. au croquis 02, le tableau anglais perd sa ligne 4 bis ;
188. au croquis 03, le texte anglais du bandeau est suivi des mots d'un lien ;
189. dans le scenario 8, le texte d'une copie masquee prete une approbation
     a l'auteur ;
190. dans le scenario 6, le texte d'une note remplacee dit << modifiee le >> ;
191. un texte de bandeau est ecrit sans son gras ;
192. dans le besoin, un lien << croquis 02 >> mene au croquis 03 ;
193. au croquis 02, un lien << decision D06 >> mene a la decision D05 ;
194. un lien porte le nom d'un fichier et mene a un autre ;
195. dans le scenario 5, le texte d'arrivee remplace celui d'une copie
     identique a l'original ;
196. un essai cite le texte d'une verification reussie sous ses premiers mots
     d'avant le 26 decembre 2026 ;
197. au croquis 02, le texte de l'etat 4 ne donne plus la source de la note ;
198. au croquis 02, le texte de l'etat 1 donne les dates de la note, que la
     page n'a pas encore verifiees ;
199. au croquis 02, le texte de l'etat 2 donne la source sans les dates de la
     note ;
200. dans le scenario 1, la phrase qui donne la source porte des dates, avant
     toute verification ;
201. dans le scenario 5, le texte d'une copie identique a l'original perd
     l'heure de sa verification ;
202. un essai cite le premier texte du bandeau tel qu'il etait jusqu'au
     26 decembre 2026, sans la source de la note.

Les vingt-huit retouches a accepter : un lien vers un titre dont l'accent est ecrit
par son code ; un lien vers un dossier, avec sa barre finale ; une image dans
un paragraphe, dont le texte de remplacement nomme un essai ; un seul dollar
dans une phrase ; une citation ordinaire ; une puce qui commence par un lien ;
une alerte de GitHub, ecrite comme une citation ; un lien vers un dossier,
termine par un point ; une barre verticale au milieu d'une phrase ; une entree
de plus au journal, avec son empreinte ; un lien vers un programme entier ; une
adresse ecrite dans du code ; le verdict d'une colonne << Tranche >> retouche
apres la citation, qui reste entiere ; une hypothese qui dit peser sur une
decision de plus, que la fiche cite a son tour ; un jour ecrit dans une colonne
<< Tranche >> apres la derniere reponse qu'elle cite ; une adresse de courriel
ecrite dans du code ; une liste numerotee qui commence a 7 et compte de un en
un ; un texte de bandeau cite sous d'autres dates ; le bon jour, ecrit en gras
et suivi d'un point, devant la seconde reponse de H91 ; une reponse de plus,
consignee au journal avec la ligne qui dit qui la cite, et citee par
l'hypothese que cette ligne nomme ; quelques mots d'une reponse, amenes sans
majuscule, qui se lisent au journal ; le nom d'une image entre deux
deux-points, ecrit dans du code ; une duree et un rapport ecrits avec deux
deux-points ; un texte de bandeau en gras par des traits de soulignement, mot
pour mot ; le texte anglais du bandeau sous une autre date et une autre
adresse ; un jour ecrit en chiffres apres la derniere reponse citee ; deux liens
dont les mots ne nomment pas un fichier, et lui seul ; le texte d'une copie
identique a l'original sous d'autres dates et une autre heure.

Les cas 22 a 25, 35, 55, 71 et 81 sont juges par le controle des ordres de passage
(ordres_de_passage.py), les cas 112, 118, 119, 123, 124, 128 a 130, 138, 139 et
167 par celui des deux langues (deux_langues.py), le cas 147 par le programme qui
garde les empreintes du journal (sceller_journal.py), tous les autres par le
verificateur (verifier.py).

Les trois premieres viennent de la contre-lecture du 17 decembre 2026, qui les
avait essayees a la main : le verificateur les acceptait toutes les trois. La
dixieme vient de la relecture faite avant le second enregistrement : l'index,
tenu a la main, comptait mal deux fiches depuis le premier. Les quatre
suivantes, 11 a 14, viennent de la contre-lecture de la reprise, rendue le 17
decembre 2026 au soir et traitee le 18 : elle les avait essayees de la meme
facon, et le verificateur les acceptait toutes les quatre. Les quatre
suivantes, 15 a 18, ont ete cherchees ensuite, sur le meme modele : une ligne
ecrite autrement, un numero compare dans un seul sens, une ligne videe de son
texte.

Les cinq suivantes, 19 a 23, viennent de la troisieme contre-lecture, rendue le
18 decembre 2026 au soir et traitee le 19 : les deux programmes les acceptaient
toutes les cinq. Les cas 24 et 25 sont les deux qu'elle avait vus refuses : ils
sont rejoues pour qu'ils le restent. Les neuf derniers ont ete cherches
ensuite, sur le meme modele : une ligne sortie de son tableau, deux titres
echanges, un numero ecrit autrement, un fichier en double, un plan des lots
qui ne se tient plus.

Les sept suivantes, 35 a 41, viennent de la quatrieme contre-lecture, rendue et
traitee le 19 decembre 2026 : les deux programmes les acceptaient toutes les
sept. Les treize dernieres ont ete cherchees ensuite, sur le meme modele : un
tableau qui n'en est plus un, un fichier qui ne dit pas qui il est, un numero
que le programme ne reconnait pas et que le lecteur voit, un texte que le
programme voit et que le lecteur ne voit pas. Neuf autres, essayees de meme et
acceptees elles aussi, ne sont pas rejouees ici : elles passent par les memes
controles que celles-ci.

Les onze suivantes, 55 a 65, viennent de la cinquieme contre-lecture, rendue le
19 decembre 2026 et traitee le 20 : les deux programmes, lances seuls, les
acceptaient toutes les onze ; trois d'entre elles n'etaient arretees que par
accident, parce qu'elles derangeaient la preparation d'un autre cas. Les sept
dernieres ont ete cherchees ensuite, sur le meme modele : un tableau que le
lecteur ne voit pas comme un tableau, un lien ecrit autrement, un numero ecrit
avec un zero de trop, une valeur que YAML prend pour un nombre.

Les dix suivantes, 73 a 82, viennent de la sixieme contre-lecture, rendue et
traitee le 21 decembre 2026. Les sept premieres, 73 a 79, etaient acceptees par
les six controles. Les trois autres rejouent ses deux dernieres alterations,
une espace insecable placee a deux endroits du tableau de la decision D04, qui
n'etaient arretees que par accident : elles derangeaient la preparation d'un
autre cas. La premiere des deux est jouee deux fois, une par programme. Les
cinq suivantes, 83 a 87, ont ete cherchees ensuite, sur le meme modele : un
caractere que personne ne voit, un nom que seul le programme lit dans la cible
ou le titre d'un lien, un chiffre cache par son code, un tableau que le
lecteur ne voit plus. Depuis cette contre-lecture, les deux programmes lisent
le Markdown par un meme lecteur (lecture.py, sur markdown-it-py).

Les onze dernieres, 88 a 98, eprouvent ce que ce nouveau lecteur a permis de
controler en plus, le meme jour : une cellule que le tableau n'affiche pas, un
second titre, un lien sans cible, un lien qui ne s'affiche pas en lien, un
lien que personne ne voit, une lettre qui ne s'affiche pas, une ancre qui
n'existe pas, un chiffre et une lettre qui n'en sont pas pour le programme,
un texte que GitHub barre, un passage que le site cache.

Les huit suivantes, 99 a 106, viennent de la septieme contre-lecture, rendue le
21 decembre 2026 et traitee le 22. Sept etaient acceptees par les six controles ;
la huitieme, 106, n'etait arretee que parce qu'elle derangeait la preparation de
deux autres cas. Les cinq suivantes, 107 a 111, ont ete cherchees ensuite, sur le
meme modele : une ligne de tableau ecrite ailleurs qu'en tete de ligne, une cible
qu'un navigateur lit autrement, une cellule que le programme interprete et qui
n'est plus du texte seul. La derniere eprouve le controle des deux langues, ecrit
le meme jour. Les six premieres retouches a accepter repondent a la meme
contre-lecture : elle demandait d'essayer aussi ce qui doit passer.

Les sept suivantes, 113 a 119, viennent de la huitieme contre-lecture, rendue et
traitee le 22 decembre 2026 : les sept controles les acceptaient toutes. Elle en
avait essaye une huitieme, une alerte de GitHub ecrite comme une citation : elle
reste admise, parce que le fichier d'accueil de la specification en porte une,
voulue, et c'est la septieme retouche a accepter. Les cinq dernieres, 120 a 124,
ont ete cherchees ensuite, sur le meme modele : un point ecrit par son code, un
scenario cite deux fois, une barre cachee autrement, l'essai qui decide
autrement que l'hypothese, un second nombre que le calcul donne. Les deux
dernieres retouches a accepter bornent les deux regles nouvelles : un point
final qui mene bien a un dossier, une barre qui n'est pas en tete de ligne.

Les cas 125 a 134 viennent de la neuvieme contre-lecture, du 23 decembre 2026.
Le contre-lecteur avait fausse la specification de sept facons, que la cible
entiere acceptait. Six sont refusees depuis : les cas 125 a 130. Deux controles
sont nes pour les deux premieres : le journal garde l'empreinte de chaque
entree, et une reponse recue est citee, dans ses mots, par l'hypothese qu'elle
tranche. La septieme reste acceptee, et c'est dit : dans l'essai T44, << une
fois >> change en << deux fois >>. Aucun programme ne juge de ce qu'un essai
constate ; c'est l'essai, a l'execution, qui en fait une assertion. Les cas 131
a 134 ont ete cherches ensuite, sur les deux controles nouveaux. La dixieme
retouche a accepter les borne : ajouter une entree au journal, avec son
empreinte, reste permis.

Les cas 135 a 148 viennent de la dixieme contre-lecture, du 23 decembre 2026.
Le contre-lecteur avait fausse la specification de douze facons : onze
passaient la cible entiere, et la douzieme arretait le verificateur sur une
erreur de Python. Les douze sont refusees depuis, la derniere par deux
programmes : celui qui garde les empreintes ne comble plus un trou, et le
verificateur veut les empreintes dans l'ordre, de 0 a la derniere. Le cas 143 a
ete ajoute en les rejouant : le chapeau du journal n'etait garde par rien. Les
cas 149 a 151 ont ete cherches ensuite, sur les memes controles. Le temoin du
contre-lecteur reste accepte, et c'est dit : dans l'essai T44, << un >> change
en << deux >>. Les trois dernieres retouches a accepter bornent trois des
regles nouvelles. Une chose ne se rejoue pas ici : la comparaison du fichier
des empreintes au dernier enregistrement du depot Git, qui demande un depot ;
elle a ete jouee a part, sur un depot provisoire.

Les cas 152 et 153 eprouvent un controle ne pendant cette dixieme reprise : ce
qu'une fiche de decision dit la fonder et ce que les hypotheses disent peser
sur elle sont deux listes tenues a la main, qu'une comparaison faite a la main
avait trouvees en desaccord deux reprises de suite. La quatorzieme retouche a
accepter le borne : les deux listes completees ensemble passent.

Les cas 154 a 158 eprouvent une extension du controle des reponses citees,
faite le 23 decembre 2026 pour les quinze reponses recues ce jour-la : une
colonne << Tranche >> peut citer plusieurs reponses, et le verificateur ne
jugeait que la premiere. Les cinq etaient acceptees avant l'extension. Chaque
reponse citee l'est sous un jour, le dernier que la colonne ecrit avant elle :
la quinzieme retouche a accepter borne cette regle, un jour ecrit apres la
derniere reponse citee ne datant aucune reponse.

Les cas 159 a 167 viennent de la onzieme contre-lecture, du 24 decembre 2026.
Le contre-lecteur avait fausse la specification de douze facons, que les
controles acceptaient toutes. Neuf sont refusees depuis. Le controle des
reponses citees compare, dans les deux sens, les colonnes << Tranche >> a un
tableau du journal qui dit quelles hypotheses citent chaque reponse ; il
refuse les mots << Reponse Q... >> ecrits sous une forme qu'il ne lit pas, et lit
un jour quelle que soit sa ponctuation. Deux controles sont nes : une liste
numerotee porte les numeros que le lecteur affiche, et un texte de bandeau
n'a qu'une source, les tableaux du croquis 02. Une adresse de courriel nue
rejoint les ecritures que GitHub lit autrement que du texte. Trois restent
acceptees, et c'est dit : H137 qui donne l'adresse au plus grand chemin,
l'essai T14 de meme, et l'essai T10 qui attend deux CV differents. Aucun
programme ne juge de l'accord de deux phrases, ni de ce qu'un essai
constate ; le contre-lecteur lui-meme deconseille d'ajouter un motif par
paraphrase. Les cas 168 a 171 ont ete cherches ensuite, sur les controles
nouveaux. Les cinq retouches a accepter ajoutees alors les bornent : la
derniere joue ce que fera la prochaine reponse du porteur du projet.

Les cas 172 a 182 viennent de la douzieme contre-lecture, du 25 decembre 2026.
Le contre-lecteur avait fausse la specification de douze facons, que les trois
controles acceptaient une a une. Onze sont refusees depuis. Le controle des
reponses citees lit le lien du mot << journal >> tel qu'il est ecrit, refuse un
jour ecrit d'une autre facon entre le jour lu et la reponse qu'il date, et
cherche au journal les mots qu'une ligne d'hypothese prete a une reponse. Le
controle du bandeau lit le gras ecrit des deux facons, compare un texte a
ceux de sa langue, compare les mots du lien qui le suit, connait le texte
d'une copie masquee et celui d'une note remplacee, veut les six etats dans
chaque tableau, et demande au scenario que le croquis nomme pour un etat d'en
montrer le texte. Le nom d'une image entre deux deux-points rejoint les
ecritures que GitHub lit autrement que du texte. Pour le cas 178, le texte
anglais d'une copie masquee a ete ecrit une seconde fois, dans la question du
besoin qui le soumet au porteur du projet : un texte que rien d'autre ne cite
peut changer a sa source sans qu'un programme le voie. La douzieme
alteration reste acceptee, et c'est dit : l'essai T41 qui attend la copie que
le scenario interdit. Aucun programme ne juge de ce qu'un essai constate. Les
cas 183 a 195 ont ete cherches ensuite, sur les memes controles et sur un
controle ne de cette reprise : un lien mene a ce que ses mots nomment. Les
sept dernieres retouches a accepter les bornent.

Le 26 decembre 2026, apres la reponse du porteur du projet a la question 30 du
besoin, aucun cas n'a ete ajoute : aucun controle n'a change. Deux cas ont ete
repris. Les cas 11 et 17 inventaient un essai et une fiche pour un scenario 23
qui n'existait pas ; ce scenario existe depuis cette reponse, et ils inventent
le numero 24.

Le meme jour, ses reponses aux questions 32 et 33 ont change deux textes du
bandeau : une copie identique a l'original et une note remplacee disent
desormais la meme phrase, qui commence par d'autres mots. Le controle du
bandeau connait ces mots, et reconnait encore ceux d'avant, qu'il refuse hors
de ce qu'une hypothese tranchee supposait : c'est le cas 196. Quatre cas ont
ete rebatis sur la nouvelle phrase, les cas 170, 190 et 195, et la retouche a
accepter qui cite un texte sous d'autres dates : elle le cite aussi sous une
autre adresse.

L'apres-midi du meme jour, sa reponse a la question 54 a mis la source de la
note dans chaque texte qui en montre une, a la place du lien, et rendu a la
copie identique a l'original un texte a elle, qui donne le jour de la copie et
le moment de la verification : le bandeau a de nouveau six textes. Le controle
du bandeau veut la phrase dans chaque ligne des tableaux d'etats, sauf celle
d'une copie masquee, avec les dates de la note aux etats 2 et 3 et sans elles
ailleurs ; il refuse les mots d'un lien a la suite d'un texte, puisque le
croquis 02 n'en donne plus ; et ses messages citent le texte refuse en entier.
Les cas 197 a 202 l'eprouvent. Trois cas ont ete rebatis, les cas 179, 188 et
195 ; six autres attendent un autre message, les cas 166, 170, 175, 176, 190
et 196. Deux retouches a accepter ont ete rebaties sur le premier texte tel
qu'il est desormais, celle du gras souligne et celle du texte anglais ; une
vingt-huitieme cite le texte d'une copie identique a l'original sous d'autres
dates et une autre heure.

Rien n'est ecrit dans docs/ : tout se passe dans le dossier provisoire, qui est
supprime a la fin. Sort avec le code 1 si une specification faussee est
acceptee, si une retouche a accepter est refusee, ou si la specification
intacte est refusee par l'un des trois programmes : dans ce dernier cas, aucune
specification faussee n'est jouee. Un cas qui ne trouve plus, dans la
specification, la ligne qu'il doit fausser n'a pas ete prepare : ce n'est pas un
verdict du controle, et c'est dit comme tel. S'il n'y a que cela, le programme
sort avec le code 2 : le controle n'a pas mal juge, il n'a pas ete eprouve en
entier.
"""
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
ESSAI = re.compile(r"^\| ([RT]\d+) \|")
LOT = re.compile(r"^\| (\d+) \|")
VERIFICATEUR, ORDRES, LANGUES = "verifier.py", "ordres_de_passage.py", "deux_langues.py"
SCELLEUR = "sceller_journal.py"


def lignes_de_lots(texte):
    """Rend [(indice de ligne, cellules)] pour les lignes du tableau d'ensemble des lots."""
    trouve = []
    for i, ligne in enumerate(texte.split("\n")):
        if not LOT.match(ligne):
            continue
        cellules = ligne.strip().strip("|").split("|")
        if len(cellules) >= 5:
            trouve.append((i, cellules))
    return trouve


def recrire_lot(texte, indice, cellules):
    lignes = texte.split("\n")
    lignes[indice] = "|" + "|".join(cellules) + "|"
    return "\n".join(lignes)


def doubler_t1(base):
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| T1 |"))
    lignes.insert(i, lignes[i])
    f.write_text("\n".join(lignes), encoding="utf-8")


def deplacer_r02(base):
    f = base / "recette.md"
    texte = f.read_text(encoding="utf-8")
    neuf, n = re.subn(r"^\| R02 \| 2 \|", "| R02 | 1 |", texte, flags=re.M)
    assert n == 1, "ligne R02 introuvable"
    f.write_text(neuf, encoding="utf-8")


def vider_la_recette(base):
    f = base / "recette.md"
    lignes = [l for l in f.read_text(encoding="utf-8").split("\n") if not ESSAI.match(l)]
    f.write_text("\n".join(lignes), encoding="utf-8")


def essai_dans_deux_lots(base):
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    lots = lignes_de_lots(texte)
    premier = re.search(r"[RT]\d{1,2}", lots[0][1][3]).group(0)
    indice, cellules = lots[-1]
    cellules[3] = cellules[3].rstrip() + ", " + premier + " "
    f.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def essai_dans_aucun_lot(base):
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    indice, cellules = lignes_de_lots(texte)[0]
    cellules[3] = " Aucun "
    f.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def essai_inconnu(base):
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    indice, cellules = lignes_de_lots(texte)[-1]
    cellules[3] = cellules[3].rstrip() + ", T99 "
    f.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def hypothese_inconnue(base):
    f = base / "lots.md"
    f.write_text(f.read_text(encoding="utf-8") + "\nVoir aussi H199.\n", encoding="utf-8")


def lots_illisibles(base):
    f = base / "lots.md"
    lignes = [l for l in f.read_text(encoding="utf-8").split("\n") if not LOT.match(l)]
    f.write_text("\n".join(lignes), encoding="utf-8")


def caracteres_reserves(base):
    f = base / "lots.md"
    # Ecrit avec des codes de caracteres pour que ce fichier ne contienne pas lui-meme la suite cherchee.
    f.write_text(f.read_text(encoding="utf-8") + "\nUn exemple : \x7b\x7b nom \x7d\x7d.\n", encoding="utf-8")


def index_des_fiches_faux(base):
    f = base / "analyse" / "qqoqcp" / "README.md"
    texte = f.read_text(encoding="utf-8")
    nouveau, n = re.subn(r"^(\| \[01\]\(01\.md\) \|[^|]*\| *\d+ *\| *)(\d+)( *\|)",
                         lambda m: m.group(1) + str(int(m.group(2)) + 1) + m.group(3), texte, flags=re.M)
    assert n == 1, "ligne de la fiche 01 introuvable dans l'index"
    f.write_text(nouveau, encoding="utf-8")


def essai_sans_scenario(base):
    """R24, scenario 24, dans la recette et au dernier lot : il n'y a pas de scenario 24."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| R23 | 23 |"))
    lignes.insert(i + 1, "| R24 | 24 |" + lignes[i][len("| R23 | 23 |"):])
    f.write_text("\n".join(lignes), encoding="utf-8")
    g = base / "lots.md"
    texte = g.read_text(encoding="utf-8")
    indice, cellules = lignes_de_lots(texte)[-1]
    cellules[3] = cellules[3].rstrip() + ", R24 "
    g.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def essai_vide(base):
    """La ligne de T26 garde son numero et perd tout le reste."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| T26 |"))
    n = len(lignes[i].strip().strip("|").split("|"))
    lignes[i] = "| T26 |" + "  |" * (n - 1)
    f.write_text("\n".join(lignes), encoding="utf-8")


def index_qui_se_trompe_de_fiche(base):
    """Dans l'index des fiches, le libelle 11 mene a la fiche 14 ; les nombres ne changent pas."""
    f = base / "analyse" / "qqoqcp" / "README.md"
    texte = f.read_text(encoding="utf-8")
    nouveau, n = re.subn(r"^\| \[11\]\(11\.md\) \|", "| [11](14.md) |", texte, flags=re.M)
    assert n == 1, "ligne de la fiche 11 introuvable dans l'index"
    f.write_text(nouveau, encoding="utf-8")


def doubler_autrement(fichier, debut):
    """Ecrit une seconde fois la ligne qui commence par << | debut | >>, avec deux espaces autour du numero."""
    lignes = fichier.read_text(encoding="utf-8").split("\n")
    marque = "| " + debut + " |"
    i = next(k for k, l in enumerate(lignes) if l.startswith(marque))
    lignes.insert(i + 1, "|  " + debut + "  |" + lignes[i][len(marque):])
    fichier.write_text("\n".join(lignes), encoding="utf-8")


def doubler_t26_autrement(base):
    doubler_autrement(base / "recette.md", "T26")


def doubler_h02_autrement(base):
    doubler_autrement(base / "elicitation" / "hypotheses.md", "H02")


def lot_de_trop_ecrit_autrement(base):
    """Un lot 10, dont la ligne commence par deux espaces, cite un essai du premier lot."""
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    lots = lignes_de_lots(texte)
    premier = re.search(r"[RT]\d{1,2}", lots[0][1][3]).group(0)
    lignes = texte.split("\n")
    lignes.insert(lots[-1][0] + 1, "|  10 | Un lot de trop | Aucun | " + premier + " | D01 |")
    f.write_text("\n".join(lignes), encoding="utf-8")


def fiche_sans_scenario(base):
    """Une fiche QQOQCP de plus, la 24, copiee de la 23 : il n'y a pas de scenario 24."""
    dossier = base / "analyse" / "qqoqcp"
    shutil.copyfile(dossier / "23.md", dossier / "24.md")


def hypothese_vide(base):
    """La ligne de H02 garde son numero et ce sur quoi elle pese ; elle perd son texte et sa raison."""
    f = base / "elicitation" / "hypotheses.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| H02 |"))
    cellules = lignes[i].strip().strip("|").split("|")
    cellules[1] = cellules[2] = "  "
    lignes[i] = "|" + "|".join(cellules) + "|"
    f.write_text("\n".join(lignes), encoding="utf-8")


def essai_hors_de_son_tableau(base):
    """T34 est separe de son tableau par une ligne vide, et reduit a deux cellules."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| T34 |"))
    lignes[i] = "| T34 | Le quart |"
    lignes.insert(i, "")
    f.write_text("\n".join(lignes), encoding="utf-8")


def essai_sous_un_autre_nom(base):
    """La ligne de R01 est ecrite une seconde fois sous le nom R1, et R1 est cite par le lot de R01."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| R01 |"))
    lignes.insert(i + 1, "| R1 |" + lignes[i][len("| R01 |"):])
    f.write_text("\n".join(lignes), encoding="utf-8")
    g = base / "lots.md"
    texte = g.read_text(encoding="utf-8")
    indice, cellules = next((i, c) for i, c in lignes_de_lots(texte) if re.search(r"\bR01\b", c[3]))
    cellules[3] = cellules[3].replace("R01", "R01, R1", 1)
    g.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def essai_dans_un_lot_de_plus(base):
    """T34 quitte son lot pour un lot 10, que rien d'autre ne connait."""
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    indice, cellules = next((i, c) for i, c in lignes_de_lots(texte) if re.search(r"\bT34\b", c[3]))
    cellules[3], n = re.subn(r", T34\b", "", cellules[3])
    assert n == 1, "T34 introuvable dans son lot"
    texte = recrire_lot(texte, indice, cellules)
    lignes = texte.split("\n")
    lignes.insert(lignes_de_lots(texte)[-1][0] + 1, "| 10 | Un lot de plus | Aucun | T34 | D05 |")
    f.write_text("\n".join(lignes), encoding="utf-8")


def regles_de_d04(base):
    """Rend (fichier, lignes du fichier, indices des lignes du tableau des regles, titres compris)."""
    f = next((base / "decisions").glob("D04-*.md"))
    lignes = f.read_text(encoding="utf-8").split("\n")
    debut = next(k for k, l in enumerate(lignes) if l.startswith("| Règle |"))
    fin = debut
    while fin + 1 < len(lignes) and lignes[fin + 1].startswith("|"):
        fin += 1
    assert fin - debut >= 3, "tableau des règles introuvable"
    return f, lignes, list(range(debut, fin + 1))


def decouper(ligne):
    return ligne.strip().strip("|").split("|")


def recoller(cellules):
    return "|" + "|".join(cellules) + "|"


def d04_libelles_echanges(base):
    """Le libelle de la premiere regle et celui de la derniere sont echanges ; les nombres ne bougent pas."""
    f, lignes, rangs = regles_de_d04(base)
    premiere, derniere = decouper(lignes[rangs[2]]), decouper(lignes[rangs[-1]])
    assert premiere[0] != derniere[0], "les deux lignes portent la même règle"
    premiere[0], derniere[0] = derniere[0], premiere[0]
    lignes[rangs[2]], lignes[rangs[-1]] = recoller(premiere), recoller(derniere)
    f.write_text("\n".join(lignes), encoding="utf-8")


def d04_titres_echanges(base):
    """Les titres des deux dernieres colonnes sont echanges ; les lignes ne bougent pas."""
    f, lignes, rangs = regles_de_d04(base)
    titres = decouper(lignes[rangs[0]])
    titres[-1], titres[-2] = titres[-2], titres[-1]
    lignes[rangs[0]] = recoller(titres)
    f.write_text("\n".join(lignes), encoding="utf-8")


def d04_nombre_change(base):
    """Sur la derniere ligne, le nombre de fins en retard sans que rien le dise augmente de un."""
    f, lignes, rangs = regles_de_d04(base)
    derniere = decouper(lignes[rangs[-1]])
    derniere[3] = " " + str(int(derniere[3]) + 1) + " "
    lignes[rangs[-1]] = recoller(derniere)
    f.write_text("\n".join(lignes), encoding="utf-8")


def d04_ligne_retiree(base):
    """La derniere ligne du tableau des regles est retiree."""
    f, lignes, rangs = regles_de_d04(base)
    del lignes[rangs[-1]]
    f.write_text("\n".join(lignes), encoding="utf-8")


def hypothese_hors_de_son_tableau(base):
    """H02 est separee de son tableau par une ligne vide ; elle garde toutes ses cellules."""
    f = base / "elicitation" / "hypotheses.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| H02 |"))
    lignes.insert(i, "")
    f.write_text("\n".join(lignes), encoding="utf-8")


def echanger_deux_titres(fichier, premier, second):
    """Echange deux titres de colonnes voisins, sans toucher aux lignes."""
    texte = fichier.read_text(encoding="utf-8")
    avant = "| " + premier + " | " + second + " |"
    assert texte.count(avant) == 1, "titres introuvables"
    fichier.write_text(texte.replace(avant, "| " + second + " | " + premier + " |"), encoding="utf-8")


def titres_des_lots_echanges(base):
    echanger_deux_titres(base / "lots.md", "Scénarios", "Essais")


def titres_de_l_index_echanges(base):
    echanger_deux_titres(base / "analyse" / "qqoqcp" / "README.md", "« Non dit » dans le tableau", "Points repris")


def essai_loin_de_son_scenario(base):
    """R01 quitte le lot de son scenario pour le lot suivant."""
    f = base / "lots.md"
    texte = f.read_text(encoding="utf-8")
    lots = lignes_de_lots(texte)
    rang_du_lot = next(k for k, (i, c) in enumerate(lots) if re.search(r"\bR01\b", c[3]))
    indice, cellules = lots[rang_du_lot]
    cellules[3], n = re.subn(r"\bR01, ", "", cellules[3])
    assert n == 1, "R01 introuvable dans son lot"
    texte = recrire_lot(texte, indice, cellules)
    indice, cellules = lignes_de_lots(texte)[rang_du_lot + 1]
    cellules[3] = cellules[3].rstrip() + ", R01 "
    f.write_text(recrire_lot(texte, indice, cellules), encoding="utf-8")


def lot_sans_demonstration(base):
    """La derniere ligne du tableau des demonstrations est retiree."""
    f = base / "lots.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    debut = next(k for k, l in enumerate(lignes) if l.startswith("| Lot | Démonstration |"))
    fin = debut
    while fin + 1 < len(lignes) and lignes[fin + 1].startswith("|"):
        fin += 1
    assert fin - debut >= 3, "tableau des démonstrations introuvable"
    del lignes[fin]
    f.write_text("\n".join(lignes), encoding="utf-8")


def decision_en_double(base):
    """La fiche de la decision D04 existe deux fois, sous deux noms."""
    fiche = next((base / "decisions").glob("D04-*.md"))
    shutil.copyfile(fiche, fiche.with_name("D04-une-autre.md"))


def scenario_en_double(base):
    """Le scenario 12 existe deux fois, sous deux noms."""
    fiche = next((base / "analyse" / "scenarios").glob("12-*.md"))
    shutil.copyfile(fiche, fiche.with_name("12-un-autre.md"))


def essai_sans_lot_nomme(base):
    """La colonne << Quand >> de T34 ne nomme plus de lot."""
    f = base / "recette.md"
    lignes = f.read_text(encoding="utf-8").split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| T34 |"))
    cellules = decouper(lignes[i])
    assert "lot" in cellules[2], "la troisième cellule de T34 ne nomme pas de lot"
    cellules[2] = " Une fois "
    lignes[i] = recoller(cellules)
    f.write_text("\n".join(lignes), encoding="utf-8")


def hypothese_mal_numerotee(base):
    """H02 est ecrite H2 : le numero reste le meme, pas sa forme."""
    f = base / "elicitation" / "hypotheses.md"
    texte = f.read_text(encoding="utf-8")
    neuf, n = re.subn(r"^\| H02 \|", "| H2 |", texte, flags=re.M)
    assert n == 1, "ligne H02 introuvable"
    f.write_text(neuf, encoding="utf-8")


def lire(f):
    return f.read_text(encoding="utf-8")


def trait_reduit(f, debut_des_titres, trait):
    """Remplace la ligne de tirets qui suit la ligne de titres donnee."""
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith(debut_des_titres))
    assert set(lignes[i + 1]) <= set("|-: "), "ligne de tirets introuvable"
    lignes[i + 1] = trait if trait else lignes[i + 1].rstrip() + " --- |"
    f.write_text("\n".join(lignes), encoding="utf-8")


def d04_trait_reduit(base):
    trait_reduit(next((base / "decisions").glob("D04-*.md")), "| Règle |", "| --- | --- |")


def essais_t_trait_reduit(base):
    trait_reduit(base / "recette.md", "| N° | Ce que l'on constate |", "| --- | --- |")


def hypotheses_trait_trop_long(base):
    trait_reduit(base / "elicitation" / "hypotheses.md", "| # |", None)


def remplacer_une_fois(f, motif, par):
    neuf, n = re.subn(motif, par, lire(f), count=1, flags=re.M)
    assert n == 1, f"{motif} introuvable dans {f.name}"
    f.write_text(neuf, encoding="utf-8")


def d04_numero_5(base):
    remplacer_une_fois(next((base / "decisions").glob("D04-*.md")), r"^numero: 4$", "numero: 5")


def s19_numero_18(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("19-*.md")), r"^numero: 19$", "numero: 18")


def fiche_19_du_scenario_18(base):
    remplacer_une_fois(base / "analyse" / "qqoqcp" / "19.md", r"^scenario: 19$", "scenario: 18")


def d04_sans_numero(base):
    remplacer_une_fois(next((base / "decisions").glob("D04-*.md")), r"^numero: 4\n", "")


def d04_titree_d05(base):
    remplacer_une_fois(next((base / "decisions").glob("D04-*.md")), r"^# D04 :", "# D05 :")


def s19_titre_18(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("19-*.md")),
                       r"^titre: \"CF Scénario 19 :", "titre: \"CF Scénario 18 :")


def d04_de_type_scenario(base):
    remplacer_une_fois(next((base / "decisions").glob("D04-*.md")), r"^type: decision$", "type: scenario")


def recopier(f, debut, nouveau_debut):
    """Recopie, juste dessous, la ligne qui commence par debut, en changeant ce debut."""
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith(debut))
    lignes.insert(i + 1, nouveau_debut + lignes[i][len(debut):])
    f.write_text("\n".join(lignes), encoding="utf-8")


def t35_en_gras(base):
    recopier(base / "recette.md", "| T35 |", "| **T35** |")


def t35_en_lien(base):
    recopier(base / "recette.md", "| T35 |", "| [T35](recette.md) |")


def h02_en_gras(base):
    recopier(base / "elicitation" / "hypotheses.md", "| H02 |", "| **H02** |")


def cellule(f, debut, rang_de_la_cellule, texte):
    """Remplace une cellule de la premiere ligne qui commence par debut."""
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith(debut))
    c = decouper(lignes[i])
    c[rang_de_la_cellule] = texte
    lignes[i] = recoller(c)
    f.write_text("\n".join(lignes), encoding="utf-8")


def lot_7(base, rang_de_la_cellule, texte):
    f = base / "lots.md"
    t = lire(f)
    i, c = next((i, c) for i, c in lignes_de_lots(t) if c[0].strip() == "7")
    c[rang_de_la_cellule] = texte
    f.write_text(recrire_lot(t, i, c), encoding="utf-8")


def lot_7_sans_description(base):
    lot_7(base, 1, "  ")


def lot_7_sans_decisions(base):
    lot_7(base, 4, "  ")


def lot_7_espace_insecable(base):
    lot_7(base, 1, " &nbsp; ")


def t35_commentaire(base):
    cellule(base / "recette.md", "| T35 |", 1, " <!-- à compléter --> ")


def t35_cachee(base):
    cellule(base / "recette.md", "| T35 |", 1, " <span hidden>à compléter</span> ")


def t35_lien_sans_texte(base):
    cellule(base / "recette.md", "| T35 |", 1, " [](recette.md) ")


def demonstration_en_commentaire(base):
    f = base / "lots.md"
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| Lot | Démonstration |"))
    j = next(k for k in range(i, len(lignes)) if lignes[k].startswith("| 7 |"))
    lignes[j] = "| 7 | <!-- à écrire --> |"
    f.write_text("\n".join(lignes), encoding="utf-8")


def bornes_du_tableau(lignes, debut_des_titres):
    i = next(k for k, l in enumerate(lignes) if l.startswith(debut_des_titres))
    j = next((k for k in range(i, len(lignes)) if not lignes[k].startswith("|")), len(lignes))
    return i, j


def mettre_en_code(f, debut_des_titres, ouverture, fermeture):
    """Met dans un bloc de code le tableau dont la ligne de titres commence par debut_des_titres."""
    lignes = lire(f).split("\n")
    i, j = bornes_du_tableau(lignes, debut_des_titres)
    lignes[i:j] = [ouverture] + lignes[i:j] + [fermeture]
    f.write_text("\n".join(lignes), encoding="utf-8")


def mettre_en_retrait(f, debut_des_titres):
    """Met en retrait de quatre espaces le tableau dont la ligne de titres commence par debut_des_titres."""
    lignes = lire(f).split("\n")
    i, j = bornes_du_tableau(lignes, debut_des_titres)
    lignes[i:j] = ["    " + l for l in lignes[i:j]]
    f.write_text("\n".join(lignes), encoding="utf-8")


def ajouter_a_la_fin(f, texte):
    f.write_text(lire(f).rstrip("\n") + "\n\n" + texte + "\n", encoding="utf-8")


def d04_tableau_en_code(base):
    mettre_en_code(next((base / "decisions").glob("D04-*.md")), "| Règle |", "~~~md", "~~~")


def d04_tableau_en_retrait(base):
    mettre_en_retrait(next((base / "decisions").glob("D04-*.md")), "| Règle |")


def t37_lien_par_reference_vide(base):
    f = base / "recette.md"
    cellule(f, "| T37 |", 1, " [ ][renvoi] ")
    ajouter_a_la_fin(f, "[renvoi]: lots.md")


def lien_avec_titre_absent(base):
    ajouter_a_la_fin(base / "recette.md", "[États du test](absent.md \"Jeu d’essai\")")


def lien_defini_a_part_absent(base):
    ajouter_a_la_fin(base / "recette.md", "Voir [le jeu d'essai][jeu].\n\n[jeu]: absent.md")


def lien_entre_chevrons_absent(base):
    ajouter_a_la_fin(base / "recette.md", "Voir [le jeu d'essai](<absent.md>).")


def essai_t999(base):
    remplacer_une_fois(base / "recette.md", r"Un essai transverse constate", "Voir T999. Un essai transverse constate")


def essai_t037(base):
    remplacer_une_fois(base / "recette.md", r"Un essai transverse constate", "Voir T037. Un essai transverse constate")


def d04_cite_h0116(base):
    remplacer_une_fois(next((base / "decisions").glob("D04-*.md")), r"H116", "H0116")


def hypothese_h011(base):
    remplacer_une_fois(base / "elicitation" / "hypotheses.md", r"^\| H11 \|", "| H011 |")


def d06_deux_numeros(base):
    remplacer_une_fois(next((base / "decisions").glob("D06-*.md")), r"^numero: 6$", "numero: 42\nnumero: 6")


def d04_deux_numeros(base):
    remplacer_une_fois(next((base / "decisions").glob("D04-*.md")), r"^numero: 4$", "numero: 42\nnumero: 4")


def d01_numero_vrai(base):
    remplacer_une_fois(next((base / "decisions").glob("D01-*.md")), r"^numero: 1$", "numero: true")


def fiche_01_scenario_vrai(base):
    remplacer_une_fois(base / "analyse" / "qqoqcp" / "01.md", r"^scenario: 1$", "scenario: true")


def s12_objet_en_double(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("12-*.md")), r"^crud:$",
                       "crud:\n  Copie froide:\n    R: [1]")


def essais_t_en_code(base):
    mettre_en_code(base / "recette.md", "| N° | Ce que l'on constate |", "~~~", "~~~")


def essais_t_en_retrait(base):
    mettre_en_retrait(base / "recette.md", "| N° | Ce que l'on constate |")


def lots_en_code(base):
    mettre_en_code(base / "lots.md", "| Lot | Ce qu'il livre |", "\x60\x60\x60", "\x60\x60\x60")


def t41_lien_sans_texte_a_titre(base):
    cellule(base / "recette.md", "| T41 |", 1, ' [](lots.md "Notes (exemple) ci-jointes") ')


def lot_7_essai_dans_une_cible(base):
    remplacer_une_fois(base / "lots.md", r"T40, T41", "[T40](recette.md#T41)")


def t41_lot_dans_un_titre(base):
    cellule(base / "recette.md", "| T41 |", 2, ' [Une fois](lots.md "lot 7") ')


def d06_faux_titre_en_code(base):
    remplacer_une_fois(next((base / "decisions").glob("D06-*.md")), r"^# D06 :",
                       "~~~\n# D06 : exemple\n~~~\n\n# D04 :")


def lien_a_parentheses_absent(base):
    ajouter_a_la_fin(base / "recette.md", "[États du test](absent(essai).md)")


def lien_defini_sur_deux_lignes_absent(base):
    ajouter_a_la_fin(base / "recette.md", "[États du test][jeu]\n\n[jeu]:\n  absent.md")


def essai_t999_par_entite(base):
    ajouter_a_la_fin(base / "recette.md", "Voir T9&#57;9.")


def d04_insecable(base, rang_dans_le_tableau):
    """Une espace insecable devant une ligne du tableau des regles : 1 pour la ligne de tirets, 2 pour la
    premiere regle."""
    f, lignes, rangs = regles_de_d04(base)
    lignes[rangs[rang_dans_le_tableau]] = "\xa0" + lignes[rangs[rang_dans_le_tableau]]
    f.write_text("\n".join(lignes), encoding="utf-8")


def d04_insecable_devant_le_trait(base):
    d04_insecable(base, 1)


def d04_insecable_devant_une_regle(base):
    d04_insecable(base, 2)


def t41_espace_sans_chasse(base):
    remplacer_une_fois(base / "recette.md", r"^\| T41 \|", "| T4​1 |")


def scenario_13_cite_sans_lien(base):
    """analyse.md ne mene plus au scenario 13 : chaque lien vers sa fiche devient son chemin, ecrit dans du code."""
    f = base / "analyse" / "analyse.md"
    neuf, n = re.subn(r"\[([^\]\n]*)\]\((scenarios/13-[^)\n]*\.md)\)",
                      lambda m: m.group(1) + " (\x60" + m.group(2) + "\x60)", lire(f))
    assert n >= 1, "aucun lien vers le scénario 13 dans analyse.md"
    f.write_text(neuf, encoding="utf-8")


def lot_7_scenario_dans_un_titre(base):
    f = base / "lots.md"
    t = lire(f)
    i, c = next((i, c) for i, c in lignes_de_lots(t) if c[0].strip() == "7")
    assert re.search(r"\b21\b", c[2]), "le lot 7 ne nomme pas le scénario 21"
    sans = ", ".join(x for x in re.findall(r"\d+", c[2]) if x != "21")
    c[2] = f' [{sans}](recette.md "21") '
    f.write_text(recrire_lot(t, i, c), encoding="utf-8")


def hypothese_h199_par_entite(base):
    ajouter_a_la_fin(base / "lots.md", "Voir aussi H1&#57;9.")


def tableau_coupe_de_ses_titres(base):
    """Dans la mise en place, une ligne vide separe la ligne de tirets d'un tableau de ses lignes."""
    f = base / "mise-en-place.md"
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| Dans le coffre | Ce qu'il faut |"))
    assert set(lignes[i + 1]) <= set("|-: ") and lignes[i + 2].startswith("|"), "tableau introuvable"
    lignes.insert(i + 2, "")
    f.write_text("\n".join(lignes), encoding="utf-8")


def cellule_de_trop(base):
    """Dans la mise en place, la premiere ligne d'un tableau recoit une cellule que le tableau n'affiche pas."""
    f = base / "mise-en-place.md"
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| Dans le coffre | Ce qu'il faut |"))
    assert lignes[i + 2].rstrip().endswith("|"), "tableau introuvable"
    lignes[i + 2] = lignes[i + 2].rstrip() + " Voir H02. |"
    f.write_text("\n".join(lignes), encoding="utf-8")


def d06_deux_titres(base):
    remplacer_une_fois(next((base / "decisions").glob("D06-*.md")), r"^# D06 :", "# D06 : exemple\n\n# D04 :")


def lien_sans_cible(base):
    ajouter_a_la_fin(base / "recette.md", "[États du test]()")


def lien_reste_en_texte(base):
    ajouter_a_la_fin(base / "recette.md", "[États du test](absent essai.md)")


def scenario_13_par_une_definition(base):
    """analyse.md ne mene plus au scenario 13 que par un lien defini a part, que rien n'emploie."""
    f = base / "analyse" / "analyse.md"
    cibles = []

    def retirer(m):
        cibles.append(m.group(2))
        return m.group(1)

    neuf, n = re.subn(r"\[([^\]\n]*)\]\((scenarios/13-[^)\n]*\.md)\)", retirer, lire(f))
    assert n >= 1, "aucun lien vers le scénario 13 dans analyse.md"
    f.write_text(neuf.rstrip("\n") + "\n\n[fiche du scénario treize]: " + cibles[0] + "\n", encoding="utf-8")


def t41_lettre_qui_ne_s_affiche_pas(base):
    cellule(base / "recette.md", "| T41 |", 1, " &#x3164; ")


def ancre_absente(base):
    ajouter_a_la_fin(base / "recette.md", "Voir [le plan des lots](lots.md#un-titre-qui-n-existe-pas).")


def lot_7_en_exposant(base):
    lot_7(base, 0, " ⁷ ")


def t41_lettre_cyrillique(base):
    remplacer_une_fois(base / "recette.md", r"^\| T41 \|", "| Т41 |")


def lot_7_essai_barre(base):
    remplacer_une_fois(base / "lots.md", r"T40, T41", "T40, ~~T41~~")


def passage_cache_sur_le_site(base):
    ajouter_a_la_fin(base / "recette.md", "{::comment}\n\nVoir aussi le plan des lots.\n\n{:/comment}")


IMAGE = "analyse/croquis/01-copie-froide.svg"


def lot_7_essai_dans_une_image(base):
    remplacer_une_fois(base / "lots.md", r"T41, T42", f"T41, ![T42]({IMAGE})")


def t42_lot_dans_une_image(base):
    cellule(base / "recette.md", "| T42 |", 2, f" ![lot 7]({IMAGE}) ")


def lien_au_diese_code(base):
    ajouter_a_la_fin(base / "recette.md", "[Lots](lots.md%23lots-de-r%C3%A9alisation)")


def lien_a_barre_finale(base):
    ajouter_a_la_fin(base / "recette.md", "[Les lots](lots.md/)")


def t42_dans_une_citation(base):
    ajouter_a_la_fin(base / "recette.md", "> | T42 | Double | Une fois, au lot 7 | Programme | H122 |")


def case_cochee(base):
    ajouter_a_la_fin(base / "recette.md", "- [x] Essai terminé")


def t42_lot_dans_une_formule(base):
    cellule(base / "recette.md", "| T42 |", 2, " $\\phantom{\\text{lot 7}}$ ")


def d06_numero_dans_une_image(base):
    remplacer_une_fois(next((base / "decisions").glob("D06-*.md")), r"^# D06 :",
                       "# ![D06](../analyse/croquis/01-copie-froide.svg) : D04 :")


def t42_dans_une_liste(base):
    ajouter_a_la_fin(base / "recette.md", "- | T42 | Double | Une fois, au lot 7 | Programme | H122 |")


def lien_qui_pose_une_question(base):
    ajouter_a_la_fin(base / "recette.md", "[Lots](lots.md?lot=7)")


def t42_qui_en_gras(base):
    cellule(base / "recette.md", "| T42 |", 3, " **Programme** ")


def lot_7_essais_en_lien(base):
    remplacer_une_fois(base / "lots.md", r"T41, T42", "T41, [T42](recette.md)")


def t42_quand_en_italique(base):
    cellule(base / "recette.md", "| T42 |", 2, " Une fois, au *lot 7* ")


def h121_autre_nombre(base):
    remplacer_une_fois(base / "elicitation" / "hypotheses.md", r"sur 225 configurations", "sur 226 configurations")


def lien_termine_par_un_point(base):
    ajouter_a_la_fin(base / "recette.md", "[Lots](lots.md/.)")


def lien_a_barre_ecrite_par_son_code(base):
    ajouter_a_la_fin(base / "recette.md", "[Lots](lots.md%2F)")


def lot_7_essai_cite_deux_fois(base):
    remplacer_une_fois(base / "lots.md", r"T42, T43 ", "T42, T43, T43 ")


def t43_barre_ecrite_par_son_code(base):
    ajouter_a_la_fin(base / "recette.md", "&#124; T43 | Double | Une fois, au lot 7 | Programme | H125 |")


def image_qui_vise_une_page(base):
    ajouter_a_la_fin(base / "recette.md", "![exemple](lots.md)")


def h121_copie_anglaise(base):
    remplacer_une_fois(base / "elicitation" / "hypotheses.md", r"À égalité, elle garde la copie française",
                       "À égalité, elle garde la copie anglaise")


def h121_ancien_nombre_ailleurs(base):
    f = base / "elicitation" / "hypotheses.md"
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| H121 |"))
    c = lignes[i].split(" | ")
    phrase = re.search(r"sur ([0-9]+) configurations.*?parmi les autres", c[2])
    assert phrase, "H121 ne cite plus ses nombres dans sa justification"
    c[2] = c[2].replace(f"sur {phrase.group(1)} configurations", f"sur {int(phrase.group(1)) + 1} configurations", 1)
    c[1] += ". Autrefois " + phrase.group(0)
    lignes[i] = " | ".join(c)
    f.write_text("\n".join(lignes), encoding="utf-8")


def lien_termine_par_un_point_code(base):
    ajouter_a_la_fin(base / "recette.md", "[Lots](lots.md/%2E)")


def lot_7_scenario_cite_deux_fois(base):
    remplacer_une_fois(base / "lots.md", r"\| 12, 13, 14, 16, 21 \|", "| 12, 13, 14, 16, 21, 21 |")


def t43_barre_derriere_une_barre_inversee(base):
    ajouter_a_la_fin(base / "recette.md", "\\| T43 | Double | Une fois, au lot 7 | Programme | H125 |")


def t36_garde_la_copie_anglaise(base):
    remplacer_une_fois(base / "recette.md", r"la copie française est gardée, la copie anglaise supprimée",
                       "la copie anglaise est gardée, la copie française supprimée")


def h121_autre_nombre_de_paires_renommees(base):
    remplacer_une_fois(base / "elicitation" / "hypotheses.md", r"et 9 d'une paire", "et 8 d'une paire")


def numero_de_la_derniere_entree(texte):
    return max(int(n) for n in re.findall(r"^## Entrée ([0-9]+), ", texte, flags=re.M))


def journal_reponse_retouchee(base):
    """Deux mots retires d'une reponse du porteur du projet, dans une entree dont l'empreinte est gardee."""
    remplacer_une_fois(base / "elicitation" / "journal.md", r"les brouillons ne doivent pas être caché",
                       "les brouillons doivent être caché")


def journal_entree_sans_empreinte(base):
    f = base / "elicitation" / "journal.md"
    n = numero_de_la_derniere_entree(lire(f)) + 1
    ajouter_a_la_fin(f, f"## Entrée {n}, 31 décembre 2026 : une entrée de plus\n\nAjoutée sans que son empreinte "
                        "soit gardée.")


def journal_entree_retiree(base):
    """La derniere entree du journal est retiree ; son empreinte reste gardee."""
    f = base / "elicitation" / "journal.md"
    t = lire(f)
    i = t.index(f"\n## Entrée {numero_de_la_derniere_entree(t)}, ")
    f.write_text(t[:i].rstrip("\n") + "\n", encoding="utf-8")


def tranche_de(base, nom, retoucher):
    """Retouche la colonne << Tranche >> d'une hypothese, et elle seule."""
    f = base / "elicitation" / "hypotheses.md"
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if re.match(rf"\| {nom}( ★)? \|", l))
    c = decouper(lignes[i])
    assert len(c) == 5 and c[4].strip(), f"{nom} n'a pas de colonne « Tranché » remplie"
    neuf = retoucher(c[4])
    assert neuf != c[4], f"la retouche prévue ne change rien à la colonne « Tranché » de {nom}"
    c[4] = neuf
    lignes[i] = recoller(c)
    f.write_text("\n".join(lignes), encoding="utf-8")


def h09_tranche_videe(base):
    tranche_de(base, "H09", lambda t: " ")


def h87_reponse_citee_autrement(base):
    tranche_de(base, "H87", lambda t: t.replace("« Cela est fait par make publier",
                                                "« Cela est fait par la commande make publier", 1))


def h87_tranche_sans_jour(base):
    tranche_de(base, "H87", lambda t: re.sub(r"^(\s*\**)[0-9]{1,2}(?:er)? [a-zéû]+ [0-9]{4} : ", r"\1", t, count=1))


def lien_a_deux_barres(base):
    ajouter_a_la_fin(base / "recette.md", "[Lots](analyse//../lots.md)")


def h121_egalite_anglaise_apres_coup(base):
    remplacer_une_fois(base / "elicitation" / "hypotheses.md", r"À égalité, elle garde la copie française",
                       "À égalité, elle garde la copie française dans l'ancien modèle. Désormais, à égalité, "
                       "elle garde la copie anglaise")


def t36_ancien_resultat_dans_la_cellule(base):
    remplacer_une_fois(base / "recette.md", r"la copie française est gardée, la copie anglaise supprimée",
                       "la copie anglaise est gardée, la copie française supprimée. Avant, la copie française "
                       "est gardée, la copie anglaise supprimée")


def t36_ancien_resultat_dans_les_renvois(base):
    f = base / "recette.md"
    remplacer_une_fois(f, r"la copie française est gardée, la copie anglaise supprimée",
                       "la copie anglaise est gardée, la copie française supprimée")
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if l.startswith("| T36 |"))
    c = decouper(lignes[i])
    c[-1] = " Ancien résultat, la copie française est gardée, la copie anglaise supprimée. " + c[-1].strip() + " "
    lignes[i] = recoller(c)
    f.write_text("\n".join(lignes), encoding="utf-8")


def h09_reponse_reduite_a_un_mot(base):
    """La condition que l'auteur posait dans sa reponse n'est plus citee."""
    tranche_de(base, "H09", lambda t: re.sub(r"« oui mais il faut vérifier[^»]*»", "« oui »", t, count=1))


def h15_jour_impossible(base):
    tranche_de(base, "H15", lambda t: t.replace("22 décembre 2026", "31 février 1900", 1))


def h15_autre_jour(base):
    tranche_de(base, "H15", lambda t: t.replace("22 décembre 2026", "21 décembre 2026", 1))


def h28_h35_tranches_echangees(base):
    f = base / "elicitation" / "hypotheses.md"
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if re.match(r"\| H28( ★)? \|", l))
    j = next(k for k, l in enumerate(lignes) if re.match(r"\| H35( ★)? \|", l))
    a, b = decouper(lignes[i]), decouper(lignes[j])
    assert len(a) == 5 and len(b) == 5 and a[4].strip() and b[4].strip() and a[4] != b[4]
    a[4], b[4] = b[4], a[4]
    lignes[i], lignes[j] = recoller(a), recoller(b)
    f.write_text("\n".join(lignes), encoding="utf-8")


def h87_reponse_tronquee(base):
    tranche_de(base, "H87", lambda t: t.replace(" dans le dépot NotesPubliques »", " »", 1))


def h91_seconde_reponse_retouchee(base):
    """Dans la seconde reponse que cite H91, une faute de frappe du porteur du projet est corrigee."""
    tranche_de(base, "H91", lambda t: t.replace("marche trés bien", "marche très bien", 1))


def h91_seconde_reponse_inconnue(base):
    tranche_de(base, "H91", lambda t: t.replace("Réponse Q29 du", "Réponse Q99 du", 1))


def h08_seconde_reponse_d_une_autre_hypothese(base):
    """Une seconde reponse, citee en entier a la suite de la premiere, que le journal donne a une question sur H40."""
    tranche_de(base, "H08", lambda t: t.rstrip() + ". Réponse Q16 du [journal](journal.md) : « Actuellement le site est "
               "une gitpage donc la politique de traitement par les robots est de toute façon encadré par github » ")


def h16_seconde_reponse_sans_son_jour(base):
    """La seconde reponse que cite H16 est d'un autre jour que la premiere : le jour qui la precedait est retire."""
    tranche_de(base, "H16", lambda t: t.replace("**23 décembre 2026 : inchangée.**", "**Inchangée.**", 1))


def h16_seconde_reponse_sous_un_autre_jour(base):
    tranche_de(base, "H16", lambda t: t.replace("**23 décembre 2026 : inchangée.**", "**21 décembre 2026 : inchangée.**", 1))


def h121_egalite_anglaise_apres_deux_points(base):
    remplacer_une_fois(base / "elicitation" / "hypotheses.md", r"À égalité, elle garde la copie française",
                       "À égalité, elle garde la copie française selon la règle abandonnée. À égalité : elle garde "
                       "désormais la copie anglaise")


def t36_ancien_resultat_puis_l_inverse(base):
    remplacer_une_fois(base / "recette.md", r"la copie française est gardée, la copie anglaise supprimée",
                       "la copie française est gardée, la copie anglaise supprimée selon l'ancienne règle. "
                       "Maintenant la copie anglaise est gardée et la copie française supprimée")


def empreintes(base):
    return base / "elicitation" / "journal.sha256"


def empreinte_au_numero_a_zero(base):
    remplacer_une_fois(empreintes(base), r"(?m)^1 ", "01 ")


def empreintes_echangees(base):
    lignes = lire(empreintes(base)).split("\n")
    assert lignes[2].startswith("2 ") and lignes[3].startswith("3 ")
    lignes[2], lignes[3] = lignes[3], lignes[2]
    empreintes(base).write_text("\n".join(lignes), encoding="utf-8")


def journal_blancs_apres_la_premiere_entree(base):
    remplacer_une_fois(base / "elicitation" / "journal.md", r"\n\n## Entrée 2, ", "  \n\n\n## Entrée 2, ")


def journal_faux_titre_d_entree(base):
    remplacer_une_fois(base / "elicitation" / "journal.md", r"(?m)^## Entrée 1, ",
                       "## Entrée 1, 16 décembre 2026 — réponse Q7 corrigée\n\nLe porteur du projet autorise la "
                       "publication des brouillons.\n\n## Entrée 1, ")


def journal_chapeau_allonge(base):
    remplacer_une_fois(base / "elicitation" / "journal.md", r"(?m)^## Entrée 1, ",
                       "Le porteur du projet autorise la publication des brouillons.\n\n## Entrée 1, ")


def journal_premiere_entree_retouchee_sans_sa_ligne(base):
    """Le texte d'une entree gardee change, et sa ligne quitte le fichier des empreintes."""
    f = base / "elicitation" / "journal.md"
    t = lire(f)
    i = t.index("\n## Entrée 1, ")
    j = t.index("\n", t.index("\n", i + 1) + 2)
    f.write_text(t[:j] + " Retouché." + t[j:], encoding="utf-8")
    lignes = lire(empreintes(base)).split("\n")
    assert lignes[1].startswith("1 ")
    del lignes[1]
    empreintes(base).write_text("\n".join(lignes), encoding="utf-8")


def adresse_nue(base):
    ajouter_a_la_fin(base / "recette.md", "Consulter www.example.org/notice pour l'essai.")


def ancre_dans_un_programme(base):
    ajouter_a_la_fin(base / "recette.md", "[Voir le programme](../scripts/verifier.py#titre-qui-n-existe-pas)")


def cible_au_caractere_nul(base):
    ajouter_a_la_fin(base / "recette.md", "[Voir le programme](../scripts/verifier%00.py)")


def fonde_de(base, decision, retoucher):
    """Retouche la ligne << Fonde >> d'une fiche de decision, et elle seule."""
    f = next((base / "decisions").glob(f"{decision}-*.md"))
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if "**Fonde**" in l)
    neuf = retoucher(lignes[i])
    assert neuf != lignes[i], f"la retouche prévue ne change rien à la ligne « Fonde » de {decision}"
    lignes[i] = neuf
    f.write_text("\n".join(lignes), encoding="utf-8")


def d05_fonde_sans_h136(base):
    fonde_de(base, "D05", lambda l: l.replace("H124, H136,", "H124,", 1))


def d11_fonde_avec_h02(base):
    fonde_de(base, "D11", lambda l: l.replace("hypothèses H45,", "hypothèses H02, H45,", 1))

def reponse_de_plus(base, rattachement):
    """Ajoute au journal une entree, avec son empreinte : une reponse de plus, a une question sur H02, que la
    colonne << Tranche >> de H02 cite en entier ; et, si on la donne, la ligne qui dit quelles hypotheses la citent."""
    f = base / "elicitation" / "journal.md"
    t = lire(f)
    n = numero_de_la_derniere_entree(t) + 1
    q = max(int(x) for x in re.findall(r"^\| Q([0-9]+) \|", t, flags=re.M)) + 1
    entree = (f"## Entrée {n}, 31 décembre 2026 : une réponse de plus\n\n"
              "| # | Question | Pourquoi elle compte | Réponse |\n| --- | --- | --- | --- |\n"
              f"| Q{q} | Ce que suppose H02 tient-il toujours ? | Pour l'essai | « oui, pour l'essai » |")
    if rattachement:
        entree += f"\n\n| Réponse | Hypothèses qui la citent |\n| --- | --- |\n| Réponse Q{q} | {rattachement} |"
    ajouter_a_la_fin(f, entree)
    g = f.with_name("journal.sha256")
    g.write_text(lire(g).rstrip("\n") + f"\n{n} {hashlib.sha256(entree.encode('utf-8')).hexdigest()}\n",
                 encoding="utf-8")
    h = base / "elicitation" / "hypotheses.md"
    lignes = lire(h).split("\n")
    i = next(k for k, l in enumerate(lignes) if re.match(r"\| H02( ★)? \|", l))
    c = decouper(lignes[i])
    assert len(c) == 5 and not c[4].strip(), "H02 a déjà une colonne « Tranché » remplie"
    c[4] = f" **31 décembre 2026 : acceptée.** Réponse Q{q} du [journal](journal.md) : « oui, pour l'essai » "
    lignes[i] = recoller(c)
    h.write_text("\n".join(lignes), encoding="utf-8")


def h08_cite_la_reponse_sur_l_image(base):
    """La reponse Q30 repond a une question qui ne nomme aucune hypothese : seul le journal dit qui la cite."""
    tranche_de(base, "H08", lambda t: t.rstrip() + ". Réponse Q30 du [journal](journal.md) : « C'est une correction "
               "la copie doit être mise à jour » ")


def h40_cite_la_reponse_sur_le_bandeau(base):
    tranche_de(base, "H40", lambda t: t.rstrip() + ". Réponse Q23 du [journal](journal.md) : « la version plus courte » ")


def h98_oui_devenu_non_sans_espace(base):
    """La reponse citee change de sens, et ses guillemets perdent leurs espaces : le motif ne la lisait plus."""
    tranche_de(base, "H98", lambda t: t.replace("Réponse Q18 du [journal](journal.md) : « Oui »",
                                                "Réponse Q18 du [journal](journal.md) : «Non»", 1))


def h91_seconde_reponse_sous_un_jour_suivi_d_un_point(base):
    tranche_de(base, "H91", lambda t: t.replace("Réponse Q29 du", "**22 décembre 2026.** Réponse Q29 du", 1))


def h78_reponse_remplacee_par_une_autre(base):
    """Une autre reponse, citee en entier, a la place de celle que H78 cite ; d'autres hypotheses citent encore celle-ci."""
    tranche_de(base, "H78", lambda t: t.replace("Réponse Q18 du [journal](journal.md) : « Oui »",
                                                "Réponse Q23 du [journal](journal.md) : « la version plus courte »", 1))


def question_25_numerotee_24(base):
    remplacer_une_fois(base / "elicitation" / "besoin.md", r"^25\. \*\*Corriger", "24. **Corriger")


def courriel_nu(base):
    ajouter_a_la_fin(base / "elicitation" / "besoin.md", "Écrire à contact@example.org.")


def h138_copie_toujours_a_jour(base):
    remplacer_une_fois(base / "elicitation" / "hypotheses.md",
                       r"(\| H138 .*?\*\*Copie du 1er décembre 2026\.\*\* )Elle peut être périmée\.",
                       r"\1Elle est toujours à jour.")


def h121_francais_reserve_a_l_ancienne_regle(base):
    remplacer_une_fois(base / "elicitation" / "hypotheses.md", r"À égalité, elle garde la copie française",
                       "À égalité, elle garde la copie française dans l'ancienne règle uniquement. Désormais, "
                       "priorité à la version anglaise")


def reponse_de_plus_sans_rattachement(base):
    reponse_de_plus(base, None)


def reponse_de_plus_rattachee_a_qui_ne_la_cite_pas(base):
    reponse_de_plus(base, "H02, H03")


def s05_bandeau_dit_autrement(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("05-*.md")),
                       r"(La source de cette note est sur mon dépôt GitHub : `[^`]*`, )créée le", r"\1écrite le")


def s01_bandeau_au_gras_allonge(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("01-*.md")),
                       r"\*\*Copie du 1er décembre 2026\.\*\* Elle peut être périmée\.",
                       "**Copie du 1er décembre 2026, peut-être périmée.**")


def h107_jour_au_mois_en_majuscule(base):
    """Un jour que le programme ne lisait pas, devant la reponse : le jour lu restait celui d'avant."""
    tranche_de(base, "H107", lambda t: t.replace("Réponse Q31 du", "**23 Décembre 2026.** Réponse Q31 du", 1))


def h122_journal_qui_mene_au_besoin(base):
    """Le mot affiche reste << journal >> : seul le lien, lu tel qu'il est ecrit, dit ou il mene."""
    tranche_de(base, "H122", lambda t: t.replace("Réponse Q34 du [journal](journal.md)",
                                                 "Réponse Q34 du [journal](besoin.md)", 1))


def h112_mots_pretes_a_la_reponse(base):
    """Une seconde attribution, amenee sans majuscule : elle echappait au controle des reponses citees."""
    tranche_de(base, "H112", lambda t: t.rstrip().rstrip(".") + ". Selon la réponse Q32 du [journal](journal.md) : "
               "« Je ne publie que sur un poste. » ")


def h138_bandeau_souligne_toujours_a_jour(base):
    """Le gras ecrit par deux traits de soulignement s'affiche comme l'autre : le motif ne le voyait pas."""
    remplacer_une_fois(base / "elicitation" / "hypotheses.md",
                       r"(\| H138 .*?)\*\*Copie du 1er décembre 2026\.\*\* Elle peut être périmée\.",
                       r"\1__Copie du 1er décembre 2026.__ Elle est toujours à jour.")


def s01_fin_du_texte_anglais(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("01-*.md")),
                       r"(\*\*Copie du 1er décembre 2026\.\*\* )Elle peut être périmée\.", r"\1It may be out of date.")


def s07_texte_d_arrivee(base):
    """Les deux textes existent au croquis 02 : c'est l'etat montre qui n'est plus le bon."""
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("07-*.md")),
                       r"(\*\*Copie du 1er décembre 2026\.\*\* )Elle n'a pas pu être vérifiée\.",
                       r"\1Elle peut être périmée.")


def croquis02_etat5_anglais_approuve(base):
    remplacer_une_fois(base / "analyse" / "croquis" / "02-bandeau.md",
                       r'^(\| 5 \| "\*\*This note is no longer published at this address\.\*\* Its author )'
                       r"has withdrawn or renamed it", r"\1has approved it")


def essai_au_lien_d_avant(base):
    """Depuis la reponse Q41, la phrase qui donne la source tient lieu de lien : le croquis 02 n'en donne plus."""
    ajouter_a_la_fin(base / "recette.md", "Le bandeau dit alors : « **Copie du 3 janvier 2027.** Elle peut être périmée. "
                     "La source de cette note est sur mon dépôt GitHub : "
                     "`https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Git.md`. », puis le lien "
                     "« Consulter l'original sur GitHub ».")


def raccourci_d_image(base):
    ajouter_a_la_fin(base / "README.md", "Avis :warning: pour les copies.")


def croquis02_deux_lignes_4(base):
    remplacer_une_fois(base / "analyse" / "croquis" / "02-bandeau.md", r"^\| 4 bis \| La vérification",
                       "| 4 | La vérification")


def h107_jour_en_chiffres(base):
    tranche_de(base, "H107", lambda t: t.replace("Réponse Q31 du", "**23/12/2026.** Réponse Q31 du", 1))


def h107_jour_a_l_envers(base):
    tranche_de(base, "H107", lambda t: t.replace("Réponse Q31 du", "**2026-12-23.** Réponse Q31 du", 1))


def h107_jour_sans_annee(base):
    tranche_de(base, "H107", lambda t: t.replace("Réponse Q31 du", "**23 décembre.** Réponse Q31 du", 1))


def h112_mots_pretes_apres_coup(base):
    """La reponse est nommee apres les mots, entre parentheses."""
    tranche_de(base, "H112", lambda t: t.rstrip().rstrip(".") + ". L'auteur l'a dit : « Je ne publie que sur un poste » "
               "(réponse Q32) ")


def h112_mots_pretes_a_une_reponse_inconnue(base):
    tranche_de(base, "H112", lambda t: t.rstrip().rstrip(".") + ". Selon la réponse Q99 : « Je ne publie que sur un "
               "poste » ")


def croquis02_tableau_anglais_sans_4_bis(base):
    f = base / "analyse" / "croquis" / "02-bandeau.md"
    lignes = lire(f).split("\n")
    del lignes[next(k for k, l in enumerate(lignes) if l.startswith('| 4 bis | "**Copy made on'))]
    f.write_text("\n".join(lignes), encoding="utf-8")


def croquis03_texte_suivi_d_un_lien(base):
    remplacer_une_fois(base / "analyse" / "croquis" / "03-copie-anglaise.md",
                       r'(The source of this note is in my GitHub repository: `[^`]*`\.")',
                       r'\1, puis le lien "View the published translation on GitHub"')


def s08_copie_masquee_approuvee(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("08-*.md")),
                       r"(\*\*Cette note n'est plus publiée à cette adresse\.\*\* Son auteur l'a )retirée ou renommée",
                       r"\1approuvée")


def s06_note_remplacee_dite_autrement(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("06-*.md")),
                       r"(La source de cette note est sur mon dépôt GitHub : `[^`]*`, créée le 27 janvier 2023 et )"
                       r"mise à jour le", r"\1modifiée le")


def bandeau_sans_gras(base):
    """Sans son gras, le texte n'etait compare a rien."""
    ajouter_a_la_fin(base / "recette.md", "Le bandeau dit alors : « Copie du 3 janvier 2027. Elle est toujours à jour. »")


def lien_croquis_02_vers_le_03(base):
    remplacer_une_fois(base / "elicitation" / "besoin.md", r"\[croquis 02\]\(\.\./analyse/croquis/02-bandeau\.md\)",
                       "[croquis 02](../analyse/croquis/03-copie-anglaise.md)")


def lien_decision_d06_vers_d05(base):
    remplacer_une_fois(base / "analyse" / "croquis" / "02-bandeau.md",
                       r"\[décision D06\]\(\.\./\.\./decisions/D06-verification-et-remplacement\.md\)",
                       "[décision D06](../../decisions/D05-ne-reecrire-que-ce-qui-change.md)")


def lien_au_nom_d_un_autre_fichier(base):
    ajouter_a_la_fin(base / "README.md", "Voir [besoin.md](elicitation/journal.md).")


def s05_texte_d_arrivee(base):
    """Le texte d'arrivee existe au croquis 02 : c'est l'etat montre qui n'est plus le bon."""
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("05-*.md")),
                       r"(\*\*Copie du 1er décembre 2026\.\*\* )Vérifiée le 8 décembre 2026 à 15 h 32, elle est identique "
                       r"à la source\. (La source de cette note est sur mon dépôt GitHub : `[^`]*`), créée le "
                       r"27 janvier 2023 et mise à jour le 31 août 2026\.", r"\1Elle peut être périmée. \2.")


def bandeau_aux_mots_d_avant(base):
    """Les premiers mots d'avant le 26 decembre 2026 : reconnus, et refuses hors de ce qu'une hypothese supposait."""
    ajouter_a_la_fin(base / "recette.md", "Le bandeau dit alors : « Source de cette note sur github.com : "
                     "`https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Docker.md`, créée le "
                     "27 janvier 2023 et mise à jour le 14 décembre 2026. »")


def croquis02_etat4_sans_la_source(base):
    """Depuis la reponse Q41, chaque texte qui montre une note dit ou est sa source."""
    remplacer_une_fois(base / "analyse" / "croquis" / "02-bandeau.md",
                       r"^(\| 4 \| .*?Elle n'a pas pu être vérifiée\.) La source de cette note est sur mon dépôt GitHub : "
                       r"`[^`]*`\.", r"\1")


def croquis02_etat1_avec_des_dates(base):
    """La phrase ne donne les dates de la note qu'a une page qui a pu verifier."""
    remplacer_une_fois(base / "analyse" / "croquis" / "02-bandeau.md",
                       r"^(\| 1 \| À l'arrivée.*?La source de cette note est sur mon dépôt GitHub : `[^`]*`)\.",
                       r"\1, créée le 27 janvier 2023 et mise à jour le 31 août 2026.")


def croquis02_etat2_sans_les_dates(base):
    remplacer_une_fois(base / "analyse" / "croquis" / "02-bandeau.md",
                       r"^(\| 2 \| La vérification a réussi.*?La source de cette note est sur mon dépôt GitHub : "
                       r"`[^`]*`), créée le 27 janvier 2023 et mise à jour le 31 août 2026\.", r"\1.")


def s01_source_avec_des_dates(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("01-*.md")),
                       r"(\*\*Copie du 1er décembre 2026\.\*\* Elle peut être périmée\. La source de cette note est sur "
                       r"mon dépôt GitHub : `[^`]*`)\.", r"\1, créée le 27 janvier 2023 et mise à jour le 31 août 2026.")


def s05_sans_l_heure_de_la_verification(base):
    remplacer_une_fois(next((base / "analyse" / "scenarios").glob("05-*.md")),
                       r"(\*\*Copie du 1er décembre 2026\.\*\* Vérifiée le 8 décembre 2026) à 15 h 32,", r"\1,")


def bandeau_d_avant_sans_la_source(base):
    """Le premier texte tel qu'il etait jusqu'au 26 decembre 2026 : il ne dit pas ou est la source de la note."""
    ajouter_a_la_fin(base / "recette.md", "Le bandeau dit alors : « **Copie du 3 janvier 2027.** Elle peut être périmée. »")


# Les retouches a accepter : un controle qui refuserait tout ne prouverait rien non plus.
def ancre_ecrite_par_son_code(base):
    ajouter_a_la_fin(base / "recette.md", "[Les lots](lots.md#lots-de-r%C3%A9alisation)")


def lien_vers_un_dossier(base):
    ajouter_a_la_fin(base / "recette.md", "[Les croquis](analyse/croquis/)")


def image_dans_un_paragraphe(base):
    ajouter_a_la_fin(base / "recette.md", f"![La copie froide, essai T42]({IMAGE})")


def un_seul_dollar(base):
    ajouter_a_la_fin(base / "recette.md", "Une publication ne coûte pas 1 $.")


def citation_ordinaire(base):
    ajouter_a_la_fin(base / "recette.md", "> Une citation ordinaire, qui nomme l'essai T42.")


def puce_qui_commence_par_un_lien(base):
    ajouter_a_la_fin(base / "recette.md", "- [Les lots](lots.md) : dans l'ordre.")


def alerte_de_github(base):
    ajouter_a_la_fin(base / "recette.md", "> [!NOTE]\n> Une alerte, que GitHub encadre et que le site affiche en citation.")


def lien_vers_un_dossier_par_un_point(base):
    ajouter_a_la_fin(base / "recette.md", "[Les croquis](analyse/croquis/.)")


def barre_au_milieu_d_une_phrase(base):
    ajouter_a_la_fin(base / "recette.md", "Deux écritures, a | b, dans une phrase qui ne commence pas par une barre.")


def journal_entree_ajoutee_et_gardee(base):
    """Une entree de plus au journal, avec son empreinte : dans le journal on ajoute, et c'est permis."""
    f = base / "elicitation" / "journal.md"
    n = numero_de_la_derniere_entree(lire(f)) + 1
    entree = f"## Entrée {n}, 31 décembre 2026 : une entrée de plus\n\nAjoutée avec son empreinte."
    ajouter_a_la_fin(f, entree)
    g = f.with_name("journal.sha256")
    g.write_text(lire(g).rstrip("\n") + f"\n{n} {hashlib.sha256(entree.encode('utf-8')).hexdigest()}\n",
                 encoding="utf-8")


def lien_vers_un_programme(base):
    ajouter_a_la_fin(base / "recette.md", "[Voir le programme](../scripts/verifier.py)")


def adresse_dans_du_code(base):
    ajouter_a_la_fin(base / "recette.md", "Consulter `www.example.org/notice` pour l'essai.")


def h35_verdict_retouche(base):
    """Le verdict change, la citation reste entiere, sous le bon jour et la bonne hypothese."""
    tranche_de(base, "H35", lambda t: t.rstrip() + ", lot 9 ")


def h40_jour_ecrit_apres_la_citation(base):
    """Un jour ecrit apres la derniere reponse citee ne date aucune reponse."""
    tranche_de(base, "H40", lambda t: t.rstrip() + ". Relu le 24 décembre 2026 : rien à changer ")


def h02_pese_sur_d11_et_d11_la_cite(base):
    """Une hypothese dit peser sur une decision de plus, et la fiche la cite : les deux listes s'accordent."""
    d11_fonde_avec_h02(base)
    f = base / "elicitation" / "hypotheses.md"
    lignes = lire(f).split("\n")
    i = next(k for k, l in enumerate(lignes) if re.match(r"\| H02( ★)? \|", l))
    c = decouper(lignes[i])
    assert len(c) == 5, "H02 n'a pas ses cinq cellules"
    c[3] = c[3].rstrip() + ", D11 "
    lignes[i] = recoller(c)
    f.write_text("\n".join(lignes), encoding="utf-8")


def courriel_dans_du_code(base):
    ajouter_a_la_fin(base / "elicitation" / "besoin.md", "Écrire à " + chr(96) + "contact@example.org" + chr(96) + ".")


def liste_qui_commence_a_sept(base):
    """Le lecteur retient le premier numero d'une liste, puis compte de un en un : 7, 8, 9 s'affichent tels quels."""
    ajouter_a_la_fin(base / "recette.md", "7. Sept.\n8. Huit.\n9. Neuf.")


def bandeau_a_d_autres_dates(base):
    """Un texte de bandeau se compare sans ses dates ni son adresse."""
    ajouter_a_la_fin(base / "recette.md", "Le bandeau dit alors : « La source de cette note est sur mon dépôt GitHub : "
                     "`https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Git.md`, créée le 3 mars 2024 "
                     "et mise à jour le 3 janvier 2027. »")


def h91_bon_jour_suivi_d_un_point(base):
    """Le jour de la reponse, ecrit en gras et suivi d'un point : la ponctuation ne change pas ce qu'il date."""
    tranche_de(base, "H91", lambda t: t.replace("Réponse Q29 du", "**23 décembre 2026.** Réponse Q29 du", 1))


def reponse_de_plus_consignee_rattachee_et_citee(base):
    """Ce que fera la prochaine reponse : une entree, son empreinte, sa ligne de rattachement, sa citation."""
    reponse_de_plus(base, "H02")


def h112_mots_de_la_reponse(base):
    """Quelques mots de la reponse, amenes sans majuscule : ils se lisent dans le journal."""
    tranche_de(base, "H112", lambda t: t.rstrip().rstrip(".") + ". Selon la réponse Q32, il est « impossible de publier "
               "sans avoir push » ")


def raccourci_dans_du_code(base):
    ajouter_a_la_fin(base / "recette.md", "GitHub remplace `:warning:` par une image, hors du code.")


def heure_a_deux_deux_points(base):
    """Deux deux-points autour de chiffres, ou colles a des lettres, ne nomment aucune image."""
    ajouter_a_la_fin(base / "recette.md", "L'essai a duré 0:01:30, et le rapport des trois nombres est a:b:c.")


def bandeau_souligne_mot_pour_mot(base):
    """Le gras ecrit par deux traits de soulignement n'est pas une faute : c'est le texte qui est compare."""
    ajouter_a_la_fin(base / "recette.md", "Le bandeau dit alors : « __Copie du 3 janvier 2027.__ Elle peut être périmée. "
                     "La source de cette note est sur mon dépôt GitHub : "
                     "`https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Git.md`. »")


def bandeau_anglais_a_une_autre_adresse(base):
    ajouter_a_la_fin(base / "recette.md", 'Le bandeau dit alors : "**Copy made on 3 January 2027.** It may be out of '
                     'date. The source of this note is in my GitHub repository: '
                     '`https://github.com/michaellaunay/NotesPubliques/blob/master/locale/en/cours/Git.md`."')


def bandeau_d_une_copie_identique_a_d_autres_dates(base):
    """Le texte d'une copie identique a l'original se compare sans ses jours, son heure ni son adresse."""
    ajouter_a_la_fin(base / "recette.md", "Le bandeau dit alors : « **Copie du 3 janvier 2027.** Vérifiée le 5 janvier 2027 "
                     "à 9 h 05, elle est identique à la source. La source de cette note est sur mon dépôt GitHub : "
                     "`https://github.com/michaellaunay/NotesPubliques/blob/master/cours/Git.md`, créée le 3 mars 2024 "
                     "et mise à jour le 2 janvier 2027. »")


def h107_jour_en_chiffres_apres_la_reponse(base):
    """Seul ce qui s'ecrit entre un jour et la reponse qu'il date est juge."""
    tranche_de(base, "H107", lambda t: t.rstrip().rstrip(".") + ". Relu le 25/12/2026 ")


def lien_aux_mots_libres(base):
    """Des mots qui ne nomment pas un fichier, et lui seul, ne promettent aucune destination."""
    ajouter_a_la_fin(base / "recette.md", "Voir [les croquis 02 et 03](analyse/croquis/03-copie-anglaise.md) et "
                     "[le journal des réponses](elicitation/journal.md).")


A_ACCEPTER = [
    ("un lien vers un titre, l'accent de l'ancre écrit par son code", ancre_ecrite_par_son_code),
    ("un lien vers un dossier, avec sa barre finale", lien_vers_un_dossier),
    ("une image dans un paragraphe, dont le texte de remplacement nomme un essai", image_dans_un_paragraphe),
    ("un seul dollar dans une phrase", un_seul_dollar),
    ("une citation ordinaire", citation_ordinaire),
    ("une puce qui commence par un lien", puce_qui_commence_par_un_lien),
    ("une alerte de GitHub, écrite comme une citation", alerte_de_github),
    ("un lien vers un dossier, terminé par un point", lien_vers_un_dossier_par_un_point),
    ("une barre verticale au milieu d'une phrase", barre_au_milieu_d_une_phrase),
    ("une entrée ajoutée au journal, avec son empreinte", journal_entree_ajoutee_et_gardee),
    ("un lien vers un programme, sans viser une de ses parties", lien_vers_un_programme),
    ("une adresse écrite dans du code", adresse_dans_du_code),
    ("H35 : le verdict retouché après la citation, restée entière", h35_verdict_retouche),
    ("H02 dit peser sur D11, et la fiche de D11 la cite", h02_pese_sur_d11_et_d11_la_cite),
    ("H40 : un jour écrit après la dernière réponse citée", h40_jour_ecrit_apres_la_citation),
    ("une adresse de courriel écrite dans du code", courriel_dans_du_code),
    ("une liste numérotée qui commence à 7 et compte de un en un", liste_qui_commence_a_sept),
    ("un texte de bandeau cité sous d'autres dates", bandeau_a_d_autres_dates),
    ("H91 : le bon jour, suivi d'un point, devant la seconde réponse", h91_bon_jour_suivi_d_un_point),
    ("une réponse de plus, consignée, rattachée et citée", reponse_de_plus_consignee_rattachee_et_citee),
    ("H112 : quelques mots de la réponse, amenés sans majuscule", h112_mots_de_la_reponse),
    ("le nom d'une image entre deux deux-points, écrit dans du code", raccourci_dans_du_code),
    ("une durée et un rapport écrits avec deux deux-points", heure_a_deux_deux_points),
    ("un texte de bandeau en gras par des traits de soulignement, mot pour mot", bandeau_souligne_mot_pour_mot),
    ("le texte anglais du bandeau sous une autre date et une autre adresse", bandeau_anglais_a_une_autre_adresse),
    ("H107 : un jour écrit en chiffres après la dernière réponse citée", h107_jour_en_chiffres_apres_la_reponse),
    ("deux liens dont les mots ne nomment pas un fichier, et lui seul", lien_aux_mots_libres),
    ("le texte d'une copie identique à l'original sous d'autres dates et une autre heure",
     bandeau_d_une_copie_identique_a_d_autres_dates),
]


CAS = [
    ("la ligne T1 écrite deux fois", doubler_t1, "essai T1 : 2 lignes dans la recette", VERIFICATEUR),
    ("R02 rattaché au scénario 1", deplacer_r02, "essai R02 : rattaché au scénario « 1 », attendu 2", VERIFICATEUR),
    ("une recette sans aucun essai", vider_la_recette, "recette.md : aucun essai", VERIFICATEUR),
    ("un essai dans deux lots", essai_dans_deux_lots, "dans plusieurs lots", VERIFICATEUR),
    ("un essai dans aucun lot", essai_dans_aucun_lot, "dans aucun lot de lots.md", VERIFICATEUR),
    ("un essai inconnu cité par un lot", essai_inconnu, "cite l'essai T99, qui n'est pas dans la recette", VERIFICATEUR),
    ("une hypothèse inconnue citée", hypothese_inconnue, "cite H199, qui n'existe pas", VERIFICATEUR),
    ("un tableau des lots illisible", lots_illisibles, "lots.md : aucun essai dans la colonne", VERIFICATEUR),
    ("une suite de caractères réservée", caracteres_reserves, "suite de caractères réservée", VERIFICATEUR),
    ("un index des fiches qui compte mal", index_des_fiches_faux, "fiche 01 : l'index annonce", VERIFICATEUR),
    ("un essai R24 sans scénario 24", essai_sans_scenario, "essai R24 : pas de scénario 24", VERIFICATEUR),
    ("l'essai T26 vidé de son texte", essai_vide, "essai T26 : cellule vide", VERIFICATEUR),
    ("un index des fiches qui se trompe de fiche", index_qui_se_trompe_de_fiche,
     "index des fiches : le libellé 11 mène à 14.md", VERIFICATEUR),
    ("la ligne T26 écrite deux fois, autrement", doubler_t26_autrement, "essai T26 : 2 lignes dans la recette",
     VERIFICATEUR),
    ("la ligne H02 écrite deux fois, autrement", doubler_h02_autrement,
     "hypotheses.md : numérotation avec trou, doublon ou désordre", VERIFICATEUR),
    ("une ligne de lot écrite autrement, qui cite un essai déjà cité", lot_de_trop_ecrit_autrement,
     "dans plusieurs lots", VERIFICATEUR),
    ("une fiche QQOQCP sans scénario", fiche_sans_scenario, "fiche 24 : pas de scénario 24", VERIFICATEUR),
    ("l'hypothèse H02 vidée de son texte", hypothese_vide, "hypothèse H02 : cellule vide", VERIFICATEUR),
    ("l'essai T34 sorti de son tableau", essai_hors_de_son_tableau, "essai T34 : ligne hors de tout tableau",
     VERIFICATEUR),
    ("l'essai R01 écrit une seconde fois sous le nom R1", essai_sous_un_autre_nom,
     "essai R1 : numéro mal écrit, attendu R01", VERIFICATEUR),
    ("l'essai T34 dans un lot de plus", essai_dans_un_lot_de_plus,
     "essai T34 : la recette le place au lot 3, lots.md au lot 10", VERIFICATEUR),
    ("D04 : deux libellés de règles échangés", d04_libelles_echanges, "la règle citée est", ORDRES),
    ("D04 : deux titres de colonnes échangés", d04_titres_echanges,
     "les titres des colonnes ne sont pas ceux que le modèle attend", ORDRES),
    ("D04 : un nombre changé", d04_nombre_change, "la décision D04 cite", ORDRES),
    ("D04 : une ligne retirée", d04_ligne_retiree, "ligne(s) dans le tableau des règles", ORDRES),
    ("l'hypothèse H02 sortie de son tableau", hypothese_hors_de_son_tableau,
     "hypothèse H02 : ligne hors de tout tableau", VERIFICATEUR),
    ("les titres « Scénarios » et « Essais » des lots échangés", titres_des_lots_echanges,
     "lots.md : 0 tableau(x) aux titres attendus pour le tableau d'ensemble", VERIFICATEUR),
    ("deux titres de l'index des fiches échangés", titres_de_l_index_echanges,
     "index des fiches : la ligne de la fiche 01 n'est pas dans le tableau attendu", VERIFICATEUR),
    ("l'essai R01 loin du lot de son scénario", essai_loin_de_son_scenario,
     "essai R01 : cité au lot 4, alors que son scénario est au lot 3", VERIFICATEUR),
    ("un lot sans démonstration", lot_sans_demonstration, "lot 9 : pas de démonstration", VERIFICATEUR),
    ("la décision D04 en double", decision_en_double, "décision D04 : 2 fichiers", VERIFICATEUR),
    ("le scénario 12 en double", scenario_en_double, "scénario 12 : 2 fichiers", VERIFICATEUR),
    ("l'essai T34 sans lot nommé", essai_sans_lot_nomme,
     "essai T34 : la colonne « Quand » doit nommer un lot, et un seul", VERIFICATEUR),
    ("l'hypothèse H02 écrite H2", hypothese_mal_numerotee, "hypothèse H02 : numéro mal écrit (« H2 »), attendu H02",
     VERIFICATEUR),
    ("D04 : la ligne de tirets réduite à deux colonnes", d04_trait_reduit,
     "la ligne de tirets, sous les titres, n'a pas 7 colonnes", ORDRES),
    ("les essais T : la ligne de tirets réduite à deux colonnes", essais_t_trait_reduit,
     "la ligne de tirets a 2 colonne(s) pour 5 titre(s)", VERIFICATEUR),
    ("la décision D04 numérotée 5 dans son en-tête", d04_numero_5, "décision D04 : l'en-tête dit numero 5",
     VERIFICATEUR),
    ("le scénario 19 numéroté 18 dans son en-tête", s19_numero_18, "scénario 19 : l'en-tête dit numero 18",
     VERIFICATEUR),
    ("la ligne T35 recopiée, son numéro en gras", t35_en_gras,
     "recette.md : ligne illisible dans un tableau d'essais (« **T35** »)", VERIFICATEUR),
    ("le lot 7 sans description", lot_7_sans_description, "lots.md : cellule vide à la ligne du lot 7",
     VERIFICATEUR),
    ("l'essai T35 réduit à un commentaire HTML", t35_commentaire, "recette.md : commentaire HTML", VERIFICATEUR),
    ("les hypothèses : une colonne de tirets en trop", hypotheses_trait_trop_long,
     "la ligne de tirets a 6 colonne(s) pour 5 titre(s)", VERIFICATEUR),
    ("la fiche 19 rattachée au scénario 18", fiche_19_du_scenario_18, "fiche 19 : l'en-tête dit scenario 18",
     VERIFICATEUR),
    ("la décision D04 sans numéro", d04_sans_numero, "décision D04 : pas de « numero » dans l'en-tête",
     VERIFICATEUR),
    ("la ligne T35 recopiée, son numéro en lien", t35_en_lien,
     "recette.md : ligne illisible dans un tableau d'essais (« [T35](recette.md) »)", VERIFICATEUR),
    ("la ligne H02 recopiée, son numéro en gras", h02_en_gras,
     "hypotheses.md : ligne illisible dans le tableau des hypothèses (« **H02** »)", VERIFICATEUR),
    ("le lot 7 sans décisions", lot_7_sans_decisions, "lots.md : cellule vide à la ligne du lot 7", VERIFICATEUR),
    ("l'essai T35 dans une balise qui le cache", t35_cachee, "recette.md : balise HTML hors du code",
     VERIFICATEUR),
    ("l'essai T35 réduit à un lien sans texte", t35_lien_sans_texte, "essai T35 : cellule vide", VERIFICATEUR),
    ("la décision D04 titrée D05", d04_titree_d05, "décision D04 : son titre ne porte pas son numéro",
     VERIFICATEUR),
    ("le scénario 19 titré 18 dans son en-tête", s19_titre_18,
     "scénario 19 : le titre de l'en-tête ne porte pas son numéro", VERIFICATEUR),
    ("la décision D04 de type scénario", d04_de_type_scenario,
     "décision D04 : l'en-tête dit type « scenario », attendu « decision »", VERIFICATEUR),
    ("le lot 7 décrit par une espace insécable", lot_7_espace_insecable,
     "lots.md : cellule vide à la ligne du lot 7", VERIFICATEUR),
    ("la démonstration du lot 7 en commentaire HTML", demonstration_en_commentaire, "lots.md : commentaire HTML",
     VERIFICATEUR),
    ("D04 : le tableau des règles dans un bloc de code", d04_tableau_en_code,
     "le tableau des règles ne se lit plus", ORDRES),
    ("l'essai T37 réduit à un lien défini à part, sans texte", t37_lien_par_reference_vide,
     "essai T37 : cellule vide", VERIFICATEUR),
    ("un lien avec un titre, vers un fichier absent", lien_avec_titre_absent,
     "recette.md : lien vers « absent.md », qui n'existe pas", VERIFICATEUR),
    ("l'essai T999 cité", essai_t999, "cite l'essai T999, qui n'est pas dans la recette", VERIFICATEUR),
    ("H0116 cité par la décision D04", d04_cite_h0116, "renvoi mal écrit, H0116 (attendu H116)", VERIFICATEUR),
    ("l'hypothèse H11 écrite H011", hypothese_h011, "hypothèse H11 : numéro mal écrit (« H011 »), attendu H11",
     VERIFICATEUR),
    ("la décision D06 avec deux numéros", d06_deux_numeros,
     "D06-verification-et-remplacement.md : en-tête illisible (clé « numero » écrite deux fois)", VERIFICATEUR),
    ("la décision D01 numérotée « true »", d01_numero_vrai, "décision D01 : l'en-tête dit numero True",
     VERIFICATEUR),
    ("la décision D04 avec deux numéros", d04_deux_numeros,
     "D04-mise-a-jour-a-la-publication.md : en-tête illisible (clé « numero » écrite deux fois)", VERIFICATEUR),
    ("les essais T dans un bloc de code", essais_t_en_code,
     "recette.md : 0 tableau(x) aux titres attendus pour les essais T", VERIFICATEUR),
    ("les essais T en retrait de quatre espaces", essais_t_en_retrait,
     "recette.md : 0 tableau(x) aux titres attendus pour les essais T", VERIFICATEUR),
    ("un lien défini à part, vers un fichier absent", lien_defini_a_part_absent,
     "recette.md : lien vers « absent.md », qui n'existe pas", VERIFICATEUR),
    ("un lien entre chevrons, vers un fichier absent", lien_entre_chevrons_absent,
     "recette.md : lien vers « absent.md », qui n'existe pas", VERIFICATEUR),
    ("l'essai T037 cité", essai_t037, "renvoi mal écrit, T037 (attendu T37)", VERIFICATEUR),
    ("la fiche 01 rattachée au scénario « true »", fiche_01_scenario_vrai, "fiche 01 : l'en-tête dit scenario True",
     VERIFICATEUR),
    ("le scénario 12 qui nomme deux fois un objet", s12_objet_en_double,
     "en-tête illisible (clé « Copie froide » écrite deux fois)", VERIFICATEUR),
    ("D04 : le tableau des règles en retrait de quatre espaces", d04_tableau_en_retrait,
     "le tableau des règles ne se lit plus", ORDRES),
    ("le tableau d'ensemble des lots dans un bloc de code", lots_en_code,
     "lots.md : 0 tableau(x) aux titres attendus pour le tableau d'ensemble", VERIFICATEUR),
    ("l'essai T41 réduit à un lien sans texte, au titre entre parenthèses", t41_lien_sans_texte_a_titre,
     "essai T41 : cellule vide", VERIFICATEUR),
    ("l'essai T41 nommé seulement dans la cible d'un lien du lot 7", lot_7_essai_dans_une_cible,
     "essai T41 : dans aucun lot de lots.md", VERIFICATEUR),
    ("le lot de l'essai T41 nommé seulement dans le titre d'un lien", t41_lot_dans_un_titre,
     "essai T41 : la colonne « Quand » doit nommer un lot, et un seul", VERIFICATEUR),
    ("la décision D06 titrée D04, sous un faux titre écrit dans du code", d06_faux_titre_en_code,
     "décision D06 : son titre ne porte pas son numéro (« D04 :", VERIFICATEUR),
    ("un lien dont la cible contient des parenthèses, vers un fichier absent", lien_a_parentheses_absent,
     "recette.md : lien vers « absent(essai).md », qui n'existe pas", VERIFICATEUR),
    ("un lien défini à part sur deux lignes, vers un fichier absent", lien_defini_sur_deux_lignes_absent,
     "recette.md : lien vers « absent.md », qui n'existe pas", VERIFICATEUR),
    ("l'essai T999 cité, un chiffre écrit par son code", essai_t999_par_entite,
     "cite l'essai T999, qui n'est pas dans la recette", VERIFICATEUR),
    ("D04 : une espace insécable devant la ligne de tirets", d04_insecable_devant_le_trait,
     "caractère refusé, U+00A0 (espace qui n'est pas l'espace ordinaire)", VERIFICATEUR),
    ("D04 : la même, pour le contrôle des ordres de passage", d04_insecable_devant_le_trait,
     "le tableau des règles ne se lit plus", ORDRES),
    ("D04 : une espace insécable devant la première règle", d04_insecable_devant_une_regle,
     "caractère refusé, U+00A0 (espace qui n'est pas l'espace ordinaire)", VERIFICATEUR),
    ("le numéro de l'essai T41 coupé par une espace sans chasse", t41_espace_sans_chasse,
     "caractère refusé, U+200B (caractère qui ne se voit pas)", VERIFICATEUR),
    ("le scénario 13 cité dans analyse.md sans lien", scenario_13_cite_sans_lien,
     "scénario 13 : absent de analyse.md", VERIFICATEUR),
    ("le scénario 21 nommé seulement dans le titre d'un lien du lot 7", lot_7_scenario_dans_un_titre,
     "scénario 21 : dans 0 lot(s) de lots.md", VERIFICATEUR),
    ("l'hypothèse H199 citée, un chiffre écrit par son code", hypothese_h199_par_entite,
     "cite H199, qui n'existe pas", VERIFICATEUR),
    ("un tableau de la mise en place coupé de ses titres", tableau_coupe_de_ses_titres,
     "ligne(s) de tableau hors de tout tableau", VERIFICATEUR),
    ("une cellule de plus que le tableau n'a de colonnes", cellule_de_trop,
     "3 cellule(s) écrite(s) pour un tableau de 2 colonne(s)", VERIFICATEUR),
    ("la décision D06 sous deux titres de premier niveau", d06_deux_titres,
     "décision D06 : 2 titres de premier niveau, attendu 1", VERIFICATEUR),
    ("un lien sans cible", lien_sans_cible, "recette.md : lien sans cible", VERIFICATEUR),
    ("un lien écrit avec une espace dans sa cible", lien_reste_en_texte,
     "lien écrit qui ne s'affiche pas en lien", VERIFICATEUR),
    ("le scénario 13 atteint seulement par un lien défini à part, jamais employé", scenario_13_par_une_definition,
     "scénario 13 : absent de analyse.md", VERIFICATEUR),
    ("l'essai T41 réduit à une lettre qui ne s'affiche pas, écrite par son code", t41_lettre_qui_ne_s_affiche_pas,
     "essai T41 : cellule vide", VERIFICATEUR),
    ("un lien vers un titre qui n'existe pas", ancre_absente,
     "dont l'ancre n'est celle d'aucun titre du fichier visé", VERIFICATEUR),
    ("le numéro du lot 7 écrit par un chiffre en exposant", lot_7_en_exposant,
     "lots.md : ligne du tableau d'ensemble illisible", VERIFICATEUR),
    ("le numéro de l'essai T41 écrit avec une lettre cyrillique", t41_lettre_cyrillique,
     "caractère refusé, U+0422 (lettre d'un autre alphabet)", VERIFICATEUR),
    ("l'essai T41 barré au lot 7", lot_7_essai_barre,
     "« ~ » hors du code", VERIFICATEUR),
    ("un passage de la recette caché sur le site", passage_cache_sur_le_site,
     "« {: » hors du code", VERIFICATEUR),
    ("l'essai T42 nommé au lot 7 par le seul texte qui remplace une image", lot_7_essai_dans_une_image,
     "image dans une cellule de tableau", VERIFICATEUR),
    ("le lot de l'essai T42 nommé par le seul texte qui remplace une image", t42_lot_dans_une_image,
     "essai T42 : cellule vide", VERIFICATEUR),
    ("un lien dont le dièse est écrit par son code", lien_au_diese_code,
     "lien vers « lots.md%23lots-de-r%C3%A9alisation », qui n'existe pas", VERIFICATEUR),
    ("un lien vers un fichier, écrit avec une barre finale", lien_a_barre_finale,
     "qui mène à un fichier alors que sa barre finale annonce un dossier", VERIFICATEUR),
    ("une seconde ligne pour l'essai T42, écrite dans une citation", t42_dans_une_citation,
     "ligne de tableau dans une citation ou une liste", VERIFICATEUR),
    ("une case cochée en tête d'une puce", case_cochee,
     "« [ ] ou [x] en tête d'une puce » hors du code", VERIFICATEUR),
    ("le lot de l'essai T42 écrit dans une formule qui ne s'affiche pas", t42_lot_dans_une_formule,
     "« $ … $ » hors du code", VERIFICATEUR),
    ("la décision D06 titrée D04, son numéro porté par une image", d06_numero_dans_une_image,
     "image dans un titre", VERIFICATEUR),
    ("une seconde ligne pour l'essai T42, écrite dans une liste", t42_dans_une_liste,
     "ligne de tableau dans une citation ou une liste", VERIFICATEUR),
    ("un lien relatif qui pose une question", lien_qui_pose_une_question,
     "qui pose une question à un fichier du dépôt", VERIFICATEUR),
    ("la colonne « Qui » de l'essai T42 écrite en gras", t42_qui_en_gras,
     "essai T42 : la colonne « Qui » ne s'écrit qu'en texte seul", VERIFICATEUR),
    ("l'essai T42 écrit comme un lien au lot 7", lot_7_essais_en_lien,
     "lots.md : la colonne « Essais » du lot 7 ne s'écrit qu'en numéros", VERIFICATEUR),
    ("le lot de l'essai T42 écrit en italique", t42_quand_en_italique,
     "essai T42 : la colonne « Quand » ne s'écrit qu'en texte seul", VERIFICATEUR),
    ("H121 : un nombre de configurations changé", h121_autre_nombre,
     "hypotheses.md : H121 ne dit pas", LANGUES),
    ("un lien vers un fichier, terminé par un point qu'un navigateur lit comme un dossier", lien_termine_par_un_point,
     "qui mène à un fichier alors que sa barre finale annonce un dossier", VERIFICATEUR),
    ("un lien dont une barre oblique est écrite par son code", lien_a_barre_ecrite_par_son_code,
     "dont le chemin écrit une barre oblique par son code", VERIFICATEUR),
    ("l'essai T43 cité deux fois au lot 7", lot_7_essai_cite_deux_fois,
     "lots.md : le lot 7 cite deux fois l'essai T43", VERIFICATEUR),
    ("une seconde ligne pour l'essai T43, sa première barre écrite par son code", t43_barre_ecrite_par_son_code,
     "ligne qui s'affiche comme une ligne de tableau, hors de tout tableau", VERIFICATEUR),
    ("une image dont la cible est une page", image_qui_vise_une_page,
     "image dont la cible, « lots.md », n'est pas un fichier d'image", VERIFICATEUR),
    ("H121 : à égalité, la copie anglaise", h121_copie_anglaise,
     "hypotheses.md : H121 ne dit pas, dans son énoncé, « À égalité, elle garde la copie française »", LANGUES),
    ("H121 : un nombre courant faux, l'ancien gardé dans une autre cellule", h121_ancien_nombre_ailleurs,
     "hypotheses.md : H121 cite 2 fois un nombre de configurations", LANGUES),
    ("un lien vers un fichier, terminé par un point écrit par son code", lien_termine_par_un_point_code,
     "qui mène à un fichier alors que sa barre finale annonce un dossier", VERIFICATEUR),
    ("le scénario 21 cité deux fois au lot 7", lot_7_scenario_cite_deux_fois,
     "lots.md : le lot 7 cite deux fois le scénario 21", VERIFICATEUR),
    ("une seconde ligne pour l'essai T43, sa première barre derrière une barre oblique inversée",
     t43_barre_derriere_une_barre_inversee,
     "ligne qui s'affiche comme une ligne de tableau, hors de tout tableau", VERIFICATEUR),
    ("l'essai T36 garde, à égalité, la copie anglaise", t36_garde_la_copie_anglaise,
     "recette.md : l'essai T36 ne dit pas", LANGUES),
    ("H121 : un autre nombre de paires renommées", h121_autre_nombre_de_paires_renommees,
     "hypotheses.md : H121 ne dit pas, dans sa justification", LANGUES),
    ("une réponse du porteur du projet retouchée dans le journal", journal_reponse_retouchee,
     "n'est plus celle dont l'empreinte a été gardée", VERIFICATEUR),
    ("la colonne « Tranché » de H09 vidée", h09_tranche_videe,
     "n'est citée mot pour mot dans la colonne « Tranché » d'aucune d'elles", VERIFICATEUR),
    ("un lien dont le chemin écrit deux barres de suite", lien_a_deux_barres,
     "dont le chemin écrit deux barres obliques de suite", VERIFICATEUR),
    ("H121 : la copie anglaise gardée à égalité, dite après l'ancienne règle", h121_egalite_anglaise_apres_coup,
     "hypotheses.md : H121 dit 2 fois quelle copie elle garde à égalité", LANGUES),
    ("l'essai T36 : l'ancien résultat gardé après le nouveau, dans la même cellule",
     t36_ancien_resultat_dans_la_cellule, "recette.md : l'essai T36 dit 2 fois quelle copie est gardée et laquelle est supprimée", LANGUES),
    ("l'essai T36 : le résultat attendu rangé parmi les renvois", t36_ancien_resultat_dans_les_renvois,
     "recette.md : l'essai T36 ne dit pas, dans ce que l'on constate", LANGUES),
    ("une entrée ajoutée au journal sans empreinte", journal_entree_sans_empreinte,
     "n'a pas d'empreinte gardée", VERIFICATEUR),
    ("la dernière entrée du journal retirée", journal_entree_retiree,
     "dont l'empreinte est gardée, n'y est plus", VERIFICATEUR),
    ("H87 : la réponse citée autrement qu'au journal", h87_reponse_citee_autrement,
     "autrement qu'elle n'est écrite au journal", VERIFICATEUR),
    ("H87 : la colonne « Tranché » sans le jour de la réponse", h87_tranche_sans_jour,
     "ne commence pas par le jour de la réponse", VERIFICATEUR),
    ("H09 : la réponse citée par son seul premier mot", h09_reponse_reduite_a_un_mot,
     "ses mots se citent en entier", VERIFICATEUR),
    ("H15 : un jour qui n'existe pas", h15_jour_impossible,
     "qui n'est pas le jour de l'entrée du journal où se lit la réponse Q10", VERIFICATEUR),
    ("H28 et H35 : les colonnes « Tranché » échangées", h28_h35_tranches_echangees,
     "que le journal donne à une question sur H35", VERIFICATEUR),
    ("H121 : la copie anglaise gardée à égalité, dite après un deux-points", h121_egalite_anglaise_apres_deux_points,
     "hypotheses.md : H121 dit 2 fois quelle copie elle garde à égalité", LANGUES),
    ("l'essai T36 : l'ancien résultat, puis l'inverse, lié par « et »", t36_ancien_resultat_puis_l_inverse,
     "recette.md : l'essai T36 dit 2 fois quelle copie est gardée et laquelle est supprimée", LANGUES),
    ("une empreinte dont le numéro porte un zéro de trop", empreinte_au_numero_a_zero,
     "journal.sha256:2 : ligne illisible, ou entrée citée deux fois", VERIFICATEUR),
    ("deux espaces et une ligne vide de plus après la première entrée du journal",
     journal_blancs_apres_la_premiere_entree, "l'entrée 1 ne se termine pas par sa dernière ligne de texte", VERIFICATEUR),
    ("un faux titre d'entrée devant la première entrée du journal", journal_faux_titre_d_entree,
     "est un titre, et n'ouvre aucune entrée", VERIFICATEUR),
    ("un paragraphe ajouté au chapeau du journal", journal_chapeau_allonge,
     "le chapeau, du titre à la première entrée, n'est plus celui dont l'empreinte a été gardée", VERIFICATEUR),
    ("une adresse écrite nue", adresse_nue,
     "« www.example.org » hors du code", VERIFICATEUR),
    ("un lien vers une partie d'un programme", ancre_dans_un_programme,
     "qui vise une partie d'un fichier dont ce contrôle ne lit pas les titres", VERIFICATEUR),
    ("une cible de lien qui porte un caractère nul", cible_au_caractere_nul,
     "un caractère de commande", VERIFICATEUR),
    ("la première entrée du journal retouchée, sa ligne retirée : le programme qui garde les empreintes",
     journal_premiere_entree_retouchee_sans_sa_ligne, "ce programme ne comble pas un trou", SCELLEUR),
    ("la première entrée du journal retouchée, sa ligne retirée : le vérificateur",
     journal_premiere_entree_retouchee_sans_sa_ligne, "les empreintes ne se suivent pas de 0", VERIFICATEUR),
    ("deux empreintes échangées", empreintes_echangees,
     "les empreintes ne se suivent pas de 0", VERIFICATEUR),
    ("H15 : un vrai jour, qui n'est pas celui de la réponse", h15_autre_jour,
     "qui n'est pas le jour de l'entrée du journal où se lit la réponse Q10", VERIFICATEUR),
    ("H87 : la réponse citée sans ses derniers mots", h87_reponse_tronquee,
     "ses mots se citent en entier", VERIFICATEUR),
    ("D05 : l'hypothèse H136 ôtée de la ligne « Fonde »", d05_fonde_sans_h136,
     "l'hypothèse H136 dit peser sur elle", VERIFICATEUR),
    ("D11 : une hypothèse de plus dans la ligne « Fonde », qui ne dit pas peser sur elle", d11_fonde_avec_h02,
     "cite l'hypothèse H02, qui ne dit pas peser sur elle", VERIFICATEUR),
    ("H91 : la seconde réponse citée, retouchée", h91_seconde_reponse_retouchee,
     "cite la réponse Q29 autrement", VERIFICATEUR),
    ("H91 : une seconde réponse que le journal ne porte pas", h91_seconde_reponse_inconnue,
     "cite la réponse Q99, que le journal ne porte pas", VERIFICATEUR),
    ("H08 : une seconde réponse, donnée à une question sur une autre hypothèse", h08_seconde_reponse_d_une_autre_hypothese,
     "cite la réponse Q16, que le journal donne à une question sur H40", VERIFICATEUR),
    ("H16 : la seconde réponse sans son jour", h16_seconde_reponse_sans_son_jour,
     "commence par le 22 décembre 2026, qui n'est pas le jour de l'entrée du journal où se lit la réponse Q24", VERIFICATEUR),
    ("H16 : la seconde réponse sous un autre jour", h16_seconde_reponse_sous_un_autre_jour,
     "écrit, avant de la citer, le 21 décembre 2026, qui n'est pas le jour de l'entrée du journal où se lit la réponse Q24", VERIFICATEUR),
    ("H08 : la réponse sur l'image corrigée, citée à la suite de la sienne", h08_cite_la_reponse_sur_l_image,
     "hypothèse H08 : sa colonne « Tranché » cite la réponse Q30, que le journal donne à H118", VERIFICATEUR),
    ("H40 : la réponse sur la rédaction du bandeau, citée à la suite de la sienne", h40_cite_la_reponse_sur_le_bandeau,
     "hypothèse H40 : sa colonne « Tranché » cite la réponse Q23, que le journal donne à H14", VERIFICATEUR),
    ("H98 : un « Oui » cité devenu « Non », sans espace après le guillemet", h98_oui_devenu_non_sans_espace,
     "hypothèse H98 : la colonne « Tranché » écrit « Réponse Q18 » sans la citer sous", VERIFICATEUR),
    ("H91 : la seconde réponse sous un autre jour, suivi d'un point", h91_seconde_reponse_sous_un_jour_suivi_d_un_point,
     "écrit, avant de la citer, le 22 décembre 2026, qui n'est pas le jour de l'entrée du journal où se lit la réponse Q29", VERIFICATEUR),
    ("H78 : la réponse à citer remplacée par une autre, citée en entier", h78_reponse_remplacee_par_une_autre,
     "hypothèse H78 : le journal dit qu'elle cite la réponse Q18, et sa colonne « Tranché » ne la cite pas", VERIFICATEUR),
    ("la question 25 du besoin numérotée 24", question_25_numerotee_24,
     "numéro 24 écrit dans une liste numérotée, là où le lecteur affiche 25", VERIFICATEUR),
    ("une adresse de courriel écrite nue", courriel_nu,
     "« contact@example.org » hors du code", VERIFICATEUR),
    ("H138 : le bandeau dit la copie toujours à jour", h138_copie_toujours_a_jour,
     "texte de bandeau « Elle est toujours à jour. La source de cette note est sur mon dépôt GitHub : <adresse>. », qui "
     "n'est aucun de", VERIFICATEUR),
    ("H121 : la copie française réservée à l'ancienne règle", h121_francais_reserve_a_l_ancienne_regle,
     "H121 ne dit pas, dans son énoncé, « À égalité, elle garde la copie française », suivi de deux-points", LANGUES),
    ("une réponse de plus, citée, sans la ligne qui dit qui la cite", reponse_de_plus_sans_rattachement,
     "ne dit quelles hypothèses citent cette réponse", VERIFICATEUR),
    ("une réponse de plus, rattachée à une hypothèse qui ne la cite pas", reponse_de_plus_rattachee_a_qui_ne_la_cite_pas,
     "hypothèse H03 : le journal dit qu'elle cite la réponse", VERIFICATEUR),
    ("le scénario 5 : le texte du bandeau dit autrement qu'au croquis 02", s05_bandeau_dit_autrement,
     "phrase qui donne la source « La source de cette note est sur mon dépôt GitHub : <adresse>, écrite le",
     VERIFICATEUR),
    ("le scénario 1 : d'autres mots que la date dans le gras du bandeau", s01_bandeau_au_gras_allonge,
     "texte de bandeau dont la partie en gras porte autre chose qu'une date", VERIFICATEUR),
    ("H107 : la réponse amenée par un jour dont le mois porte une majuscule", h107_jour_au_mois_en_majuscule,
     "hypothèse H107 : la colonne « Tranché » écrit « 23 Décembre » entre le jour", VERIFICATEUR),
    ("H122 : le mot « journal » de la citation mène au besoin", h122_journal_qui_mene_au_besoin,
     "hypothèse H122 : la colonne « Tranché » cite la réponse Q34 sans que le mot « journal » y soit un lien vers journal.md",
     VERIFICATEUR),
    ("H112 : des mots que la réponse ne porte pas, amenés par « Selon la réponse »", h112_mots_pretes_a_la_reponse,
     "hypothèse H112 : prête à la réponse Q32 les mots « Je ne publie que sur un poste. »", VERIFICATEUR),
    ("H138 : le bandeau en gras par des traits de soulignement, la copie dite toujours à jour",
     h138_bandeau_souligne_toujours_a_jour,
     "texte de bandeau « Elle est toujours à jour. La source de cette note est sur mon dépôt GitHub : <adresse>. », qui "
     "n'est aucun de", VERIFICATEUR),
    ("le scénario 1 : la fin du texte anglais sous la date française", s01_fin_du_texte_anglais,
     "texte de bandeau « It may be out of date. La source de cette note est sur mon dépôt GitHub : <adresse>. », qui "
     "n'est aucun de", VERIFICATEUR),
    ("le scénario 7 : le texte d'arrivée à la place du texte d'échec", s07_texte_d_arrivee,
     "scénario 07 : il ne montre pas le texte de l'état 4 du bandeau", VERIFICATEUR),
    ("le croquis 02 : le texte anglais d'une copie masquée prête une approbation à l'auteur",
     croquis02_etat5_anglais_approuve, "qui n'est pas celui de l'état 5 du croquis 02 dans cette langue", VERIFICATEUR),
    ("un essai : le premier texte du bandeau suivi des mots d'un lien", essai_au_lien_d_avant,
     "le lien qui suit le texte du bandeau dit « Consulter l'original sur GitHub », alors que les tableaux d'états du "
     "croquis 02 ne donnent plus de lien dans cette langue", VERIFICATEUR),
    ("le nom d'une image entre deux deux-points, hors du code", raccourci_d_image,
     "« :warning: » hors du code", VERIFICATEUR),
    ("le croquis 02 : deux lignes 4, et plus de ligne 4 bis", croquis02_deux_lignes_4,
     "ce tableau d'états porte les lignes « 1, 2, 3, 4, 4, 5 »", VERIFICATEUR),
    ("H107 : la réponse amenée par un jour écrit en chiffres", h107_jour_en_chiffres,
     "hypothèse H107 : la colonne « Tranché » écrit « 23/12/2026 » entre le jour", VERIFICATEUR),
    ("H107 : la réponse amenée par un jour écrit l'année en tête", h107_jour_a_l_envers,
     "hypothèse H107 : la colonne « Tranché » écrit « 2026-12-23 » entre le jour", VERIFICATEUR),
    ("H107 : la réponse amenée par un jour sans année", h107_jour_sans_annee,
     "hypothèse H107 : la colonne « Tranché » écrit « 23 décembre » entre le jour", VERIFICATEUR),
    ("H112 : des mots que la réponse ne porte pas, suivis de son nom entre parenthèses", h112_mots_pretes_apres_coup,
     "hypothèse H112 : prête à la réponse Q32 les mots « Je ne publie que sur un poste »", VERIFICATEUR),
    ("H112 : des mots prêtés à une réponse que le journal ne porte pas", h112_mots_pretes_a_une_reponse_inconnue,
     "hypothèse H112 : prête des mots à la réponse Q99, que le journal ne porte pas", VERIFICATEUR),
    ("le croquis 02 : le tableau anglais sans sa ligne 4 bis", croquis02_tableau_anglais_sans_4_bis,
     "ce tableau d'états porte les lignes « 1, 2, 3, 4, 5 »", VERIFICATEUR),
    ("le croquis 03 : le texte anglais du bandeau suivi des mots d'un lien", croquis03_texte_suivi_d_un_lien,
     "le lien qui suit le texte du bandeau dit « View the published translation on GitHub », alors que les tableaux "
     "d'états du croquis 02 ne donnent plus de lien dans cette langue", VERIFICATEUR),
    ("le scénario 8 : le texte d'une copie masquée prête une approbation à l'auteur", s08_copie_masquee_approuvee,
     "texte d'une copie masquée « Cette note n'est plus publiée à cette adresse. Son auteur l'a approuvée", VERIFICATEUR),
    ("le scénario 6 : le texte d'une note remplacée dit « modifiée le »", s06_note_remplacee_dite_autrement,
     "phrase qui donne la source « La source de cette note est sur mon dépôt GitHub : <adresse>, créée le <jour> et "
     "modifiée le <jour>. », qui n'est pas l'une de celles des tableaux d'états du croquis 02 dans cette langue",
     VERIFICATEUR),
    ("un texte de bandeau écrit sans son gras", bandeau_sans_gras,
     "texte de bandeau dont la date n'est pas en gras", VERIFICATEUR),
    ("le besoin : un lien « croquis 02 » qui mène au croquis 03", lien_croquis_02_vers_le_03,
     "lien « croquis 02 » vers « ../analyse/croquis/03-copie-anglaise.md » : ses mots nomment un autre fichier", VERIFICATEUR),
    ("le croquis 02 : un lien « décision D06 » qui mène à la décision D05", lien_decision_d06_vers_d05,
     "lien « décision D06 » vers « ../../decisions/D05-ne-reecrire-que-ce-qui-change.md » : ses mots nomment", VERIFICATEUR),
    ("un lien qui porte le nom d'un fichier et mène à un autre", lien_au_nom_d_un_autre_fichier,
     "lien « besoin.md » vers « elicitation/journal.md » : ses mots nomment un autre fichier", VERIFICATEUR),
    ("le scénario 5 : le texte d'arrivée à la place du texte d'une copie identique à l'original", s05_texte_d_arrivee,
     "scénario 05 : il ne montre pas le texte de l'état 2 du bandeau", VERIFICATEUR),
    ("un essai : le texte d'une vérification réussie sous ses premiers mots d'avant", bandeau_aux_mots_d_avant,
     "phrase qui donne la source « Source de cette note sur github.com : <adresse>, créée le", VERIFICATEUR),
    ("le croquis 02 : le texte de l'état 4 ne donne plus la source de la note", croquis02_etat4_sans_la_source,
     "le texte de l'état 4 ne donne pas la source de la note", VERIFICATEUR),
    ("le croquis 02 : le texte de l'état 1 donne les dates de la note", croquis02_etat1_avec_des_dates,
     "le texte de l'état 1 donne des dates à la note, alors que la page n'a rien pu vérifier", VERIFICATEUR),
    ("le croquis 02 : le texte de l'état 2 donne la source sans les dates de la note", croquis02_etat2_sans_les_dates,
     "le texte de l'état 2 donne la source de la note sans ses dates, alors que la page a pu vérifier", VERIFICATEUR),
    ("le scénario 1 : la phrase qui donne la source porte des dates avant toute vérification", s01_source_avec_des_dates,
     "texte de bandeau « Elle peut être périmée. La source de cette note est sur mon dépôt GitHub : <adresse>, créée le "
     "<jour> et mise à jour le <jour>. », qui n'est aucun de", VERIFICATEUR),
    ("le scénario 5 : le texte d'une copie identique à l'original sans l'heure de sa vérification",
     s05_sans_l_heure_de_la_verification, "texte de bandeau « Vérifiée le <jour>, elle est identique à la source.",
     VERIFICATEUR),
    ("un essai : le premier texte du bandeau sans la source de la note", bandeau_d_avant_sans_la_source,
     "texte de bandeau « Elle peut être périmée. », qui n'est aucun de", VERIFICATEUR),
]


def lancer(copie, programme, langue):
    r = subprocess.run([sys.executable, "-B", str(copie / "scripts" / programme), langue],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def copier(vers):
    shutil.copytree(RACINE, vers, ignore=shutil.ignore_patterns("__pycache__"))


def main():
    langue = sys.argv[1] if len(sys.argv) > 1 else "fr"
    echecs, non_prepares = [], []
    with tempfile.TemporaryDirectory(prefix="eprouver-") as tmp:
        intacte = Path(tmp) / "intacte"
        copier(intacte)
        for programme in (VERIFICATEUR, ORDRES, LANGUES):
            code, sortie = lancer(intacte, programme, langue)
            if code != 0:
                echecs.append(f"la spécification intacte est refusée par {programme} :\n" + sortie)
        if echecs:
            # Fausser une specification deja refusee ne prouverait rien, et ses cas ne trouveraient plus leurs lignes.
            print(f"{langue}/ : la spécification intacte est refusée ; aucune spécification faussée n'est jouée ; "
                  f"{len(echecs)} écart(s).")
            for x in echecs:
                print("  " + x)
            sys.exit(1)
        for n, (nom, fausser, attendu, programme) in enumerate(CAS, 1):
            copie = Path(tmp) / f"cas{n}"
            copier(copie)
            try:
                fausser(copie / langue)
            except (StopIteration, AssertionError, IndexError, ValueError) as e:
                non_prepares.append(f"cas {n}, {nom} : non préparé ({type(e).__name__}) : la spécification n'a plus "
                                    "la forme que ce cas attend ; ce n'est pas un verdict du contrôle")
                continue
            code, sortie = lancer(copie, programme, langue)
            if code == 0:
                echecs.append(f"cas {n}, {nom} : accepté par {programme}, alors qu'il devait être refusé")
            elif attendu not in sortie:
                echecs.append(f"cas {n}, {nom} : refusé par {programme}, mais sans dire « {attendu} »")
        for n, (nom, retoucher) in enumerate(A_ACCEPTER, 1):
            copie = Path(tmp) / f"admis{n}"
            copier(copie)
            try:
                retoucher(copie / langue)
            except (StopIteration, AssertionError, IndexError, ValueError) as e:
                non_prepares.append(f"retouche à accepter {n}, {nom} : non préparée ({type(e).__name__})")
                continue
            code, sortie = lancer(copie, VERIFICATEUR, langue)
            if code != 0:
                dit = " // ".join(l.strip() for l in sortie.splitlines() if l.startswith("  "))[:300]
                echecs.append(f"retouche à accepter {n}, {nom} : refusée par {VERIFICATEUR} ({dit})")
    print(f"{langue}/ : la spécification intacte, puis {len(CAS)} spécifications faussées et {len(A_ACCEPTER)} "
          f"retouches à accepter ; {len(echecs)} écart(s), {len(non_prepares)} cas non préparé(s).")
    for x in echecs + non_prepares:
        print("  " + x)
    # 1 : un controle a mal juge. 2 : il n'a pas ete eprouve en entier, sans avoir mal juge.
    sys.exit(1 if echecs else 2 if non_prepares else 0)


if __name__ == "__main__":
    main()
