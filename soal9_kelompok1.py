# E-Voting System for the BEM Chairman Election
# Simple console program: lists, functions, if/elif/else, for, while, break, continue.

PIN = "bem2026"

# ---------- DATA (the lists required by the task) ----------
# candidates: [number, candidate_pair, votes]
candidates = [
    [1, "Andi - Rina", 0],
    [2, "Budi - Sari", 0],
    [3, "Citra - Dodi", 0],
]

# voters: [npm, name, faculty, has_voted]
voters = [
    ["2531001", "Ahmad", "Ilmu Komputer", False],
    ["2531002", "Bella", "Ilmu Komputer", False],
    ["2531003", "Chandra", "Ilmu Komputer", False],
    ["2531004", "Diana", "Ilmu Komputer", False],
    ["2532001", "Eko", "Ekonomi", False],
    ["2532002", "Fitri", "Ekonomi", False],
    ["2532003", "Gilang", "Ekonomi", False],
    ["2533001", "Hana", "Hukum", False],
    ["2533002", "Irfan", "Hukum", False],
    ["2533003", "Joko", "Hukum", False],
]

faculties = ["Ilmu Komputer", "Ekonomi", "Hukum"]

# vote_log: [order_no, faculty, choice]  (NO npm, so the vote stays secret)
vote_log = []

# Election state (changed by functions using the word "global")
status = "Belum Dibuka"   # Belum Dibuka / Dibuka / Ditutup
round_number = 1          # 1 = first round, 2 = second round


# ---------- INPUT HELPERS ----------
def get_number(prompt, low, high):
    """Keep asking until the user types a whole number between low and high."""
    while True:
        text = input(prompt).strip()
        if not text.isdigit():          # letters, empty, negatives -> not OK
            print("Input harus angka.")
            continue                    # skip the rest, ask again
        number = int(text)
        if number < low or number > high:
            print(f"Masukkan angka {low}-{high}.")
            continue
        return number                   # valid, leave the loop and the function


def find_voter(npm):
    """Return the voter row that has this NPM, or None if not found."""
    for voter in voters:
        if voter[0] == npm:
            return voter
    return None


# ---------- SCREENS ----------
def show_menu():
    print(f"\n=== E-VOTING KETUA BEM [{status}] ===")
    print("1. Lihat pasangan calon")
    print("2. Memilih")
    print("3. Menu panitia")
    print("4. Lihat hasil")
    print("0. Keluar")


def show_candidates():
    for c in candidates:
        print(f"{c[0]}. {c[1]}")


# ---------- VOTING ----------
def vote():
    if status != "Dibuka":
        print(f"Pemilihan {status.lower()}.")
        return
    npm = input("Masukkan NPM: ").strip()
    voter = find_voter(npm)
    if voter is None:
        print(f"NPM {npm} tidak terdaftar.")
        return
    if voter[3]:
        print(f"{npm} sudah memilih.")
        return

    show_candidates()
    choice = get_number("Pilih nomor calon (0 = abstain): ", 0, len(candidates))

    # Confirmation: keep asking until the answer is y or n
    while True:
        answer = input("Yakin? (y/n): ").strip().lower()
        if answer == "y" or answer == "n":
            break
        print("Ketik y atau n.")

    if answer == "n":
        print(f"{voter[1]}: pilihan dibatalkan, belum tercatat memilih.")
        return

    record_vote(voter, choice)
    print(f"{voter[1]}: suara tercatat. Terima kasih!")


def record_vote(voter, choice):
    """Save one vote. The log gets the faculty and choice, never the NPM."""
    voter[3] = True                                  # this voter can't vote again
    if choice != 0:                                  # 0 = abstain, no candidate gets it
        for c in candidates:
            if c[0] == choice:
                c[2] = c[2] + 1
    vote_log.append([len(vote_log) + 1, voter[2], choice])


# ---------- COMMITTEE MENU ----------
def check_pin():
    """Allow up to 3 tries. Return True if the PIN is correct."""
    for attempt in range(3):
        if input("Masukkan PIN: ") == PIN:
            return True
        print(f"PIN salah ({attempt + 1}/3).")
    return False


def committee_menu():
    if not check_pin():
        print("Akses ditolak.")
        return
    while True:
        print("\n--- MENU PANITIA ---")
        print("1. Buka pemilihan")
        print("2. Tutup pemilihan")
        print("3. Mulai putaran kedua")
        print("4. Tambah pemilih")
        print("0. Kembali")
        choice = get_number("Pilih: ", 0, 4)
        if choice == 1:
            open_election()
        elif choice == 2:
            close_election()
        elif choice == 3:
            start_round_two()
        elif choice == 4:
            add_voter()
        else:
            break


def open_election():
    global status
    if status == "Belum Dibuka":
        status = "Dibuka"
        print("Pemilihan dibuka.")
    else:
        print("Pemilihan hanya bisa dibuka saat status Belum Dibuka.")


def close_election():
    global status
    if status == "Dibuka":
        status = "Ditutup"
        print("Pemilihan ditutup.")
    else:
        print("Pemilihan belum dibuka atau sudah ditutup.")


def start_round_two():
    global status, round_number, candidates
    if status != "Ditutup":
        print("Putaran kedua hanya bisa dimulai setelah pemilihan ditutup.")
        return
    result, top_two = decide_result()
    if result != "runoff":
        print("Putaran kedua tidak diperlukan.")
        return
    candidates = top_two              # keep only the 2 best candidates
    for c in candidates:
        c[2] = 0                      # reset votes
    for voter in voters:
        voter[3] = False              # everyone may vote again
    vote_log.clear()
    round_number = 2
    status = "Belum Dibuka"
    print("Putaran kedua dimulai. Silakan buka pemilihan.")


def add_voter():
    npm = input("NPM baru (7 digit): ").strip()
    if len(npm) != 7 or not npm.isdigit():
        print("NPM harus 7 digit angka.")
        return
    if find_voter(npm) is not None:
        print("NPM sudah terdaftar.")
        return
    name = input("Nama: ").strip()
    if name == "":
        print("Nama tidak boleh kosong.")
        return
    for i in range(len(faculties)):
        print(f"{i + 1}. {faculties[i]}")
    number = get_number("Pilih fakultas: ", 1, len(faculties))
    voters.append([npm, name, faculties[number - 1], False])
    print(f"Pemilih {name} ditambahkan.")


# ---------- RESULTS ----------
def count_valid_votes():
    total = 0
    for c in candidates:
        total = total + c[2]
    return total


def get_top_two():
    """Return the 2 candidates with the most votes (highest first)."""
    ordered = sorted(candidates, key=get_votes, reverse=True)
    return ordered[0:2]


def get_votes(candidate):
    return candidate[2]


def decide_result():
    """Return (result_type, data). Types: empty, winner, runoff, tie."""
    valid = count_valid_votes()
    if valid == 0:
        return "empty", None
    for c in candidates:
        if c[2] * 2 > valid:            # more than 50% of valid votes
            return "winner", c
    if round_number == 2:
        return "tie", None
    return "runoff", get_top_two()


def show_bar_chart(valid):
    for c in candidates:
        bar = ""
        for i in range(c[2]):           # one '#' for each vote
            bar = bar + "#"
        percent = c[2] / valid * 100 if valid > 0 else 0
        print(f"{c[0]} {c[1]} {bar} {c[2]} ({percent:.2f}%)")


def show_participation():
    total = len(voters)
    voted = 0
    for voter in voters:
        if voter[3]:
            voted = voted + 1
    if total == 0:
        print("Belum ada pemilih terdaftar.")
        return
    print(f"Partisipasi: {voted}/{total} ({voted / total * 100:.2f}%)")
    for faculty in faculties:
        f_total = 0
        f_voted = 0
        for voter in voters:
            if voter[2] == faculty:
                f_total = f_total + 1
                if voter[3]:
                    f_voted = f_voted + 1
        if f_total == 0:
            continue                    # skip faculties with no voters
        print(f"  {faculty} {f_voted}/{f_total} ({f_voted / f_total * 100:.2f}%)")


def show_results():
    if status != "Ditutup":
        print("Hasil belum bisa dilihat: pemilihan belum ditutup.")
        return
    valid = count_valid_votes()
    invalid = 0
    for entry in vote_log:
        if entry[2] == 0:
            invalid = invalid + 1
    print(f"\n=== HASIL PUTARAN {round_number} ===")
    show_bar_chart(valid)
    print(f"Suara sah {valid} | Tidak sah {invalid}")
    show_participation()

    result, data = decide_result()
    if result == "empty":
        print("Belum ada suara sah.")
    elif result == "winner":
        print(f"PEMENANG: {data[0]} {data[1]}")
    elif result == "runoff":
        print("Tidak ada calon di atas 50%.")
        print(f"PUTARAN KEDUA: {data[0][0]} {data[0][1]} vs {data[1][0]} {data[1][1]}")
    else:
        print("Hasil seri, keputusan diserahkan ke panitia")


# ---------- MAIN ----------
def main():
    while True:
        show_menu()
        choice = get_number("Pilih menu: ", 0, 4)
        if choice == 1:
            show_candidates()
        elif choice == 2:
            vote()
        elif choice == 3:
            committee_menu()
        elif choice == 4:
            show_results()
        else:
            print("Terima kasih!")
            break


main()
