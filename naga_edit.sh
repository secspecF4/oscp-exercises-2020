#!/bin/bash

index=0
while [ $index -lt 839 ]
do
	ip=`head -n $index ./nagasaki_ips.txt | tail -n 1`
	sed -i "0,/^$/s//$ip/" ./formatted_nagasaki.txt
	((index=index+1))

done

