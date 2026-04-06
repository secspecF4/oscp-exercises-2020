#!/bin/bash

cat access_log.txt | grep '\.js' | awk -F '/' '{print $5}' | awk '{print $1}' | sort | uniq
