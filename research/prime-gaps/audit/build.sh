g++ -O3 -DX86_64 -no-pie -Iscratch/gwnum audit/sprp.cpp scratch/gwnum/gwnum.a -l:libsqlite3.so.0 -lgmpxx -lgmp -lpthread -lm -o audit/sprp
