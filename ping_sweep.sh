#!/bin/bash

for x in $(seq 0 254)
do
	ping -c 1 '192.168.56.'$x
done
