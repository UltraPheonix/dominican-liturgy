cd /tmp/m25; mkdir -p t img; f=$1; n=$(printf %04d $f)
[ -s t/p$n.tsv ] || { pdftoppm -r 300 -f $f -l $f -gray -png -singlefile /mnt/user-data/uploads/overnight/pdfs/martyrologium_1925.pdf img/p$n; OMP_THREAD_LIMIT=1 TESSDATA_PREFIX=/tmp/tessdata tesseract img/p$n.png t/p$n -l lat --psm 3 tsv >/dev/null 2>&1; rm img/p$n.png; }
