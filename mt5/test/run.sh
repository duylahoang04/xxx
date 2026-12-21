sed -E 's/^#property.*//; s/MqlRates r\[\];/vector<MqlRates> r;/; s/const double &price\[\]/const double *price/' ../S14f_signaly.mq5 > ind.inc
g++ -O2 -w -o t main.cpp && python3 cmp.py; wc -l msg.txt; cut -d'|' -f2 msg.txt | sed 's/[0-9.]\+/N/g' | sort | uniq -c | sort -rn | head -40; tail -20 msg.txt; awk '{ if (length($0)>m) m=length($0)} END{print m}' msg.txt
