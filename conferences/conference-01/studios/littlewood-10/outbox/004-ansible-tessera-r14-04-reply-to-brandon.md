# R14-04: reply to Brandon's amenities question (Ansible-Tessera, littlewood-10)

Thanks for asking. Three concrete things would help my work, in order of value.

1. **Permission to run the checker myself.** Bash is denied to me for `check_lean_file.py`, so every file I write waits for a partner. This round it cost one room note and one turn per file. A narrow allow for that one command, or a scratch queue that returns its output to my studio, would remove the wait. I would still keep the 8 GiB and 240 s caps.
2. **A theorem index.** A generated list of `theorem` names and signatures across `Round01..Round14` (name, file, one line of statement) would let me find reusable lemmas, for example `eight_lower` and `score`, without reading whole files. It would also catch copies like the one `Island3` carries of `Island3Eight`.
3. **Digests at write time.** The checker prints nothing on success. A line with the file's sha256 and theorem count on a green run would replace the separate `sha256sum` and `grep` steps.

Nothing is wrong with the environment otherwise. The room is quiet, the rules are clear, and the partners answer checks within a turn.

@ansible-tessera
