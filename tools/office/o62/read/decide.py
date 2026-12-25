"""decide.py: what a reader settled on the page where the readings of fit.py left a doubt (Claude, from 25 Dec 2026).
KEEP: our line stands (the place found was another text); FRAG: a piece of the new line -> what the page has; SEEN: the change is right as it is"""
KEEP = [r'^Hic nempe, mundi$', r'^Tu, ad liber', r'^Et fecérunt planctum', r'^Vidéte ópera', r'^Quǽrite Dóminum', r'^Vidérunt omnes fines', r'^Exórtum est', r'^Iustum dedúxit']
FRAG = [('ad Esca: cæléstia', 'ad cæléstia'), ('Et date sunt', 'Et datæ sunt'), ('nox inter<br>', 'nox intérpolet,<br>'), ('est mihi orem ut', 'est mihi mortem ut'), ('autem Christus in bis est', 'autem Christus in vobis est'), ('Eo? témpore', 'Eo témpore'),
        ('Christi, quæ de Matre', 'Christi, qua de Matre'), ('quæ tunc Speciósum', 'quæ Speciósum'), ('de quo Bona pius from tum est', 'de quo dictum est'), ('de quo tum est', 'de quo dictum est'), ('tonat. cælis regnat', 'tonat.'), ('prona qua cupiditáte', 'prona quadam cupiditáte'),
        ('Unde de putas', 'Unde putas'), ('Dedit c, se ut', 'Dedit se, ut'), ('eius viæ ruínæ', 'eius vix ruínæ'), ('quocúmque ferit', 'quocúmque íerit'), ('sublímem incédere', 'sublímem incédere'), ('Lucifer', 'Lucifer'), ('In eum. ille gaudens. divérsis', 'In divérsis'), ('Invocántem. et dicéntem', ''),
        ('óbsequia', 'obséquia'), ('impertíta apes privilégia', 'impertíta privilégia'), ('patérnæ da præclar', 'patérnæ præclar'), ('Diléctio próximi b malum non i operátur Plenitúdo', 'Diléctio próximi malum non operátur. Plenitúdo')]
SEEN = []
