#!/bin/bash
# tanda.sh <tec|vel> <usuario> <base> <json1> <idx1> <json2> <idx2>
cd /tmp/claude-1000/s/642203703223/scratchpad/ig
python3 pub_ig.py $1 $2 $3 $4 $5 >> $1.log 2>&1
tail -1 $1.log | grep -q PARADO && exit 0
sleep 250
python3 pub_ig.py $1 $2 $3 $6 $7 >> $1.log 2>&1
echo "FIN $1" >> $1.log
