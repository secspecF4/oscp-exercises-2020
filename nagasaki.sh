#!/bin/bash

for ip1 in `seq 113 190`
do
	for ip2 in `seq 0 255`
	do
		host -t ptr 133.45.$ip1.$ip2
	done
done
