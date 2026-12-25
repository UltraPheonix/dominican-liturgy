"""calendar62.py: the calendar of the Breviary of 1962 (pars prior, pp. LXII-LXXVI), typed from the page. Class 1-3, m = Memoria only; after | the further memories of the day."""
CAL = {}
for l in '''
0101 1 Octava Nativitatis Domini
0106 1 Epiphania Domini
0113 2 Commemoratio Baptismatis D. N. I. C.
0114 3 S. Hilarii Ep., Conf. et Eccl. Doct. | S. Felicis Presb. et Mart.
0115 3 B. Francisci de Capillas Mart. O. P. | S. Pauli primi Eremitæ Conf. | S. Mauri Abb.
0116 m S. Marcelli I Papæ et Mart.
0117 3 S. Antonii Abb.
0118 3 S. Margaritæ ab Hungaria Virg. O. P. | S. Priscæ Virg. et Mart.
0120 3 Ss. Fabiani Papæ et Sebastiani Mm.
0121 3 S. Agnetis Virg. et Mart.
0122 3 S. Vincentii Mart.
0123 3 S. Raymundi de Pennafort Conf. O. P. | S. Emerentianæ Virg. et Mart.
0124 m S. Timothei Ep. et Mart.
0125 3 Conversio S. Pauli Apostoli
0126 m S. Polycarpi Ep. et Mart.
0127 3 S. Ioannis Chrysostomi Ep., Conf. et Eccl. Doct. | S. Iuliani Ep. et Conf.
0128 3 S. Petri Nolasci Conf. | S. Agnetis secundo
0129 3 S. Francisci Salesii Ep., Conf. et Eccl. Doct.
0130 m S. Martinæ Virg. et Mart.
0131 3 S. Ioannis Bosco Conf.
0201 3 S. Ignatii Ep. et Mart.
0202 2 Purificatio B. Mariæ Virg.
0203 m S. Blasii Ep. et Mart.
0204 3 S. Andreæ Corsini Ep. et Conf.
0205 3 S. Agathæ Virg. et Mart.
0206 m Ss. Vedasti et Amandi Epp. et Conff.
0207 3 S. Romualdi Abb.
0208 3 S. Ioannis de Matha Conf.
0209 3 S. Cyrilli Ep. Alexandrini, Conf. et Eccl. Doct.
0210 3 S. Scholasticæ Virg.
0211 3 Apparitio B. Mariæ Virg. Immaculatæ
0212 3 Ss. Septem Fundatorum Ordinis Servorum B. Mariæ Virg. Conff.
0213 3 S. Catharinæ de Ricciis Virg. O. P.
0214 3 B. Iordani Saxonis Conf. O. P. | S. Valentini Presb. et Mart.
0215 3 B. Henrici Susonis Conf. O. P.
0217 m B. Reginaldi Conf. O. P.
0222 2 Cathedra S. Petri Apostoli
0223 3 S. Petri Damiani Ep., Conf. et Eccl. Doct.
0224 2 S. Matthiæ Apostoli
0301 m S. Albini Ep. et Conf.
0304 3 S. Casimiri Regis Conf.
0307 1 S. Thomæ Aquinatis Conf. O. P. et Eccl. Doct.
0308 3 S. Ioannis a Deo Conf.
0309 3 S. Franciscæ Romanæ Vid.
0312 3 S. Gregorii Magni Papæ, Conf. et Eccl. Doct.
0317 3 S. Patricii Ep. et Conf.
0318 3 S. Cyrilli Ep. Hierosolymitani, Conf. et Eccl. Doct.
0319 1 S. Ioseph, Sponsi B. Mariæ Virg., Conf. et Eccl. univ. Patr.
0320 m B. Ambrosii Sansedonii Conf. O. P.
0321 3 S. Benedicti Abb.
0324 3 S. Gabrielis Archangeli
0325 1 Annuntiatio B. Mariæ Virg.
0327 3 S. Ioannis Damasceni Conf. et Eccl. Doct.
0402 3 S. Francisci de Paula Conf.
0404 3 S. Isidori Ep., Conf. et Eccl. Doct.
0405 2 S. Vincentii Ferrerii Conf. O. P.
0411 3 S. Leonis Magni Papæ, Conf. et Eccl. Doct.
0414 m Ss. Tiburtii, Valeriani et Maximi Mm.
0420 3 S. Agnetis de Monte Politiano Virg. O. P.
0421 3 S. Anselmi Ep., Conf. et Eccl. Doct.
0423 m S. Georgii Mart.
0424 3 Ss. Coronæ spineæ Domini
0425 2 S. Marci Evangelistæ
0428 3 S. Pauli a Cruce Conf. | S. Ludovici M. Grignion a Montfort Conf. O. P.
0429 2 S. Petri Martyris O. P.
0430 2 S. Catharinæ Senensis Virg. O. P.
0501 1 S. Ioseph Opificis, Sponsi B. Mariæ Virg., Conf.
0502 3 S. Athanasii Ep., Conf. et Eccl. Doct.
0503 m Ss. Alexandri, Eventii et Theoduli Mm.
0504 3 S. Monicæ Vid.
0505 3 S. Pii V Papæ et Conf. O. P.
0507 3 S. Stanislai Ep. et Mart.
0508 3 B. Mariæ Virg. omnium gratiarum Mediatricis
0509 3 S. Gregorii Nazianzeni Ep., Conf. et Eccl. Doct.
0510 2 S. Antonini Ep. et Conf. O. P. | Ss. Gordiani et Epimachi Mm.
0511 2 Ss. Philippi et Iacobi Apostolorum
0512 m Ss. Nerei, Achillei et Pancratii Mm.
0513 m B. Imeldæ Virg. O. P.
0515 3 S. Ioannis Baptistæ de la Salle Conf.
0518 3 S. Venantii Mart.
0519 3 S. Petri Cælestini Papæ et Conf. | S. Pudentianæ Virg.
0524 3 Translatio S. P. N. Dominici Conf.
0525 m S. Urbani I Papæ et Mart.
0526 3 S. Philippi Nerii Conf.
0527 3 S. Bedæ Venerabilis Conf. et Eccl. Doct.
0529 m Bb. Guillelmi O. P. et soc. Mm.
0531 2 B. Mariæ Virg. Reginæ | S. Petronillæ Virg.
0601 m S. Angelæ Mericiæ Virg.
0602 m Bb. Sadoc et soc. Mm. O. P. | Ss. Marcellini Presb. et Petri Exorcistæ Mm.
0603 m Bb. Petri Sanz Ep. et soc. Mm. O. P.
0604 3 S. Francisci Caracciolo Conf.
0606 3 S. Norberti Ep. et Conf.
0608 m S. Medardi Ep. et Conf.
0609 m Bb. Dianæ, Cæciliæ et Amatæ Virg. O. P. | Ss. Primi et Feliciani Mm.
0610 m B. Ioannis Dominici Ep. et Conf. O. P.
0611 3 S. Barnabæ Apostoli
0612 m Ss. Basilidis, Cyrini, Naboris et Nazarii Mm.
0613 3 S. Antonii de Padua Conf. et Eccl. Doct.
0614 3 S. Basilii Magni Ep., Conf. et Eccl. Doct.
0615 m Ss. Viti, Modesti et Crescentiæ Mm.
0616 m Ss. Quirici et Iulittæ Mm.
0618 3 S. Ephræm Syri Diaconi, Conf. et Eccl. Doct. | Ss. Marci et Marcelliani Mm.
0619 m Ss. Gervasii et Protasii Mm.
0622 m B. Innocentii V Papæ et Conf. O. P.
0623 2 Vigilia S. Ioannis Baptistæ
0624 1 Nativitas S. Ioannis Baptistæ
0626 3 Ss. Ioannis et Pauli Mm.
0628 2 Vigilia Ss. Petri et Pauli
0629 1 Ss. Petri et Pauli Apostolorum
0630 3 Commemoratio S. Pauli Apostoli
0701 1 Pretiosissimi Sanguinis D. N. I. C.
0702 2 Visitatio B. Mariæ V. | Ss. Processi et Martiniani Mm.
0703 3 S. Irenæi Ep. et Mart.
0705 3 S. Antonii Mariæ Zaccaria Conf.
0707 m B. Benedicti XI Papæ et Conf. O. P.
0709 3 Ss. Ioannis O. P. et soc. Mm.
0710 3 Ss. Septem Fratrum Martyrum
0711 m Bb. Ignatii Delgado, Dominici Henares O. P. Epp. et soc. Mm.
0712 3 S. Ioannis Gualberti Abb.
0713 m B. Iacobi a Voragine Ep. et Conf. O. P.
0714 3 S. Bonaventuræ Ep., Conf. et Eccl. Doct.
0715 3 S. Henrici Imperatoris Conf.
0716 m Commemoratio B. Mariæ Virg. de Monte Carmelo
0717 m B. Ceslai Conf. O. P.
0718 3 S. Camilli de Lellis Conf.
0719 3 S. Vincentii a Paulo Conf.
0720 3 S. Hieronymi Æmiliani Conf. | S. Margaritæ Virg. et Mart.
0721 m S. Praxedis Virg.
0722 3 S. Mariæ Magdalenæ
0723 m S. Apollinaris Ep. et Mart.
0724 m S. Christinæ Virg. et Mart.
0725 2 S. Iacobi Apostoli | Ss. Christophori et Cucuphatis Mm.
0726 2 S. Annæ Matris B. Mariæ Virg.
0727 m Bb. Iosephi, Melchioris Epp. O. P. et soc. Mm.
0728 m Ss. Nazarii, Celsi et Pantaleonis Mm.
0729 3 S. Marthæ Virg. | Ss. Felicis, Simplicii, Faustini et Beatricis Mm.
0730 m B. Mannes Conf. O. P. | Ss. Abdon et Sennen Mm.
0731 3 S. Ignatii Conf. | S. Germani Ep. et Conf.
0801 m Ss. Machabæorum Mm.
0802 3 S. Alfonsi Mariæ de Ligorio Ep., Conf. et Eccl. Doct. | S. Stephani I Papæ et Mart.
0804 1 S. Dominici Conf., Patris nostri
0805 3 S. Mariæ ad Nives
0806 2 Transfiguratio Domini | Ss. Xysti II Papæ, Felicissimi et Agapiti Mm.
0807 3 S. Caietani Conf. | S. Donati Ep. et Mart.
0808 m B. Ioannæ de Aza Matris S. P. N. Dominici | Ss. Cyriaci, Largi et Smaragdi Mm.
0809 3 Vigilia S. Laurentii
0810 2 S. Laurentii Mart.
0811 m S. Tiburtii Mart.
0812 3 S. Claræ Virg.
0813 m Ss. Hippolyti et soc. Mm.
0814 2 Vigilia Assumptionis | S. Eusebii Presb. et Conf.
0815 1 Assumptio B. Mariæ V.
0816 2 S. Ioachim Conf., Patris B. Mariæ Virg.
0817 3 S. Hyacinthi Conf. O. P.
0818 m S. Agapiti Mart.
0820 3 S. Bernardi Abb. et Eccl. Doct.
0821 3 S. Ioannæ Franciscæ Fremiot de Chantal Vid.
0822 2 Immaculati Cordis B. Mariæ Virg. | Ss. Timothei et Symphoriani Mm.
0824 2 S. Bartholomæi Ap.
0825 3 S. Ludovici Regis Conf.
0827 3 S. Iosephi Calasanctii Conf. | S. Rufi Ep. et Mart.
0828 2 S. Augustini Ep., Conf. et Eccl. Doct.
0829 3 Decollatio S. Ioannis Bapt. | S. Sabinæ Mart.
0830 3 S. Rosæ a Lima Virg. O. P. | Ss. Felicis et Adaucti Mm.
0831 3 S. Raymundi Nonnati Conf.
0901 m S. Ægidii Abb.
0902 3 S. Stephani Hungariæ Regis Conf.
0903 3 S. Pii X Papæ et Conf.
0904 m S. Marcelli Mart.
0906 m B. Bertrandi a Garriga Conf. O. P.
0908 2 Nativitas B. Mariæ Virg.
0909 m S. Gorgonii Mart.
0910 3 Bb. Alfonsi Navarrete O. P. et soc. Mm. | S. Nicolai a Tolentino Conf.
0911 m Ss. Proti et Hyacinthi Mm.
0912 3 Ss. Nominis Mariæ
0914 2 Exaltatio S. Crucis
0915 2 Septem Dolorum B. Mariæ Virg. | S. Nicomedis Mart.
0916 3 Ss. Cornelii Papæ et Cypriani Ep. Mm. | S. Euphemiæ Virg. et Mart.
0917 m Commemoratio Impressionis Ss. Stigmatum S. Francisci Conf. | S. Lamberti Ep. et Mart.
0918 3 B. Ioannis Massias Conf. O. P.
0919 3 Ss. Ianuarii Ep. et soc. Mm.
0920 m B. Francisci de Possadas Conf. O. P.
0921 2 S. Matthæi Apostoli et Evangelistæ
0922 m Ss. Mauritii et soc. Mm.
0924 m Commemoratio B. Mariæ Virg. de Mercede
0927 3 Ss. Cosmæ et Damiani Mm.
0929 1 S. Michaelis Archangeli
0930 3 S. Hieronymi Presb., Conf. et Eccl. Doct.
1001 m S. Remigii Ep. et Conf.
1002 3 Ss. Angelorum Custodum | S. Leodegarii Ep. et Mart.
1003 3 S. Teresiæ a Iesu Infante Virg.
1004 2 S. P. Francisci Conf., Ord. Min. Fund.
1005 3 B. Raymundi a Capua Conf. O. P.
1006 3 S. Brunonis Conf.
1007 1 B. Mariæ Virg. a Rosario
1008 3 S. Birgittæ Vid. | S. Marci Papæ et Conf. | Ss. Sergii, Bacchi, Marcelli et Apuleii Mm.
1009 3 S. Ludovici Bertrandi Conf. O. P. | Ss. Dionysii Ep. et soc. Mm.
1014 3 S. Callisti I Papæ et Mart.
1015 3 S. Teresiæ Virg.
1018 2 S. Lucæ Evangelistæ
1019 3 S. Petri de Alcantara Conf.
1021 m Ss. Ursulæ et soc. Virg. et Mart.
1024 3 S. Raphaelis Archangeli
1025 m Ss. Crispini et Crispiniani Mm.
1028 2 Ss. Simonis et Iudæ Apostolorum
1031 m S. Quintini Mart.
1101 1 Festivitas omnium Sanctorum
1102 1 Commemoratio omnium Fidelium defunctorum
1104 3 S. Caroli Ep. et Conf. | Ss. Vitalis et Agricolæ Mm.
1105 3 B. Martini de Porres Conf. O. P.
1106 3 Bb. Hieronymi, Valentini, Francisci, Hyacinthi et soc. Mm. O. P.
1108 m Ss. Quatuor Coronatorum Mm.
1109 2 Dedicatio Archibasilicæ Ss. Salvatoris | S. Theodori Mart.
1111 3 S. Martini Ep. et Conf. | S. Mennæ Mart.
1112 2 Festivitas omnium Sanctorum O. P.
1113 m S. Britii Ep. et Conf.
1115 2 S. Alberti Magni Ep., Conf. O. P. et Eccl. Doct.
1117 3 S. Gregorii Thaumaturgi Ep. et Conf.
1118 3 Dedicatio Basilicarum Ss. Petri et Pauli Apost.
1119 3 S. Elisabeth Vid.
1120 3 S. Felicis de Valois Conf.
1121 3 Præsentatio B. Mariæ Virg.
1122 3 S. Cæciliæ Virg. et Mart.
1123 3 S. Clementis I Papæ et Mart.
1124 3 S. Ioannis a Cruce Conf. et Eccl. Doct. | S. Chrysogoni Mart.
1125 3 S. Catharinæ Virg. et Mart.
1129 m S. Saturnini Mart.
1130 2 S. Andreæ Apostoli
1201 m B. Ioannis a Vercellis Conf. O. P.
1202 3 S. Bibianæ Virg. et Mart.
1203 3 S. Francisci Xaverii Conf.
1204 3 S. Petri Chrysologi Ep., Conf. et Eccl. Doct. | S. Barbaræ Virg. et Mart.
1206 3 S. Nicolai Ep. et Conf.
1207 3 S. Ambrosii Ep., Conf. et Eccl. Doct.
1208 1 Conceptio Immaculata B. Mariæ Virg.
1211 3 S. Damasi I Papæ et Conf.
1213 3 S. Luciæ Virg. et Mart.
1220 m S. Dominici Sylensis Abb.
1221 2 S. Thomæ Apostoli
1222 m Patrocinium B. Mariæ Virg.
1224 1 Vigilia Nativitatis Domini
1225 1 Nativitas Domini
1226 2 S. Stephani Protomartyris
1227 2 S. Ioannis Apostoli et Evangelistæ
1228 2 Ss. Innocentium Martyrum
1229 2 Dies infra octavam Nativitatis Domini | S. Thomæ Ep. et Mart.
1230 2 Dies infra octavam Nativitatis Domini
1231 2 Dies infra octavam Nativitatis Domini | S. Silvestri I Papæ et Conf.
'''.strip().split('\n'):
    d, c, r = l.split(' ', 2); P = [x.strip() for x in r.split('|')]; CAL[int(d)] = (c, P[0], P[1:])
