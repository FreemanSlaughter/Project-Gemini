#!/bin/bash
set -eu
cd "$(dirname "$0")"
c++ -O3 -std=c++17 -Wall -Wextra factorial.cpp -lgmpxx -lgmp -o factorial
for row in "2709 174457" "3734 121577" "3262 102881" "3357 101149" "3254 98729"; do
    read -r n a <<< "$row"
    ./factorial "$n" "$a" 10000000 300000 > "$n.txt"
done
