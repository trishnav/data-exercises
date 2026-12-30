"""Read and write files. See README.md for the details."""
import csv


def first_line(path):
    """Return the first line of a text file, without the line break."""
    with open(path, encoding="utf-8-sig") as f:
        return f.readline().rstrip("\n")


def read_rows(path):
    """Return the rows of a CSV as a list of dictionaries."""
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def csv_files(folder):
    """Return the sorted names of the .csv files in a folder."""
    return sorted(path.name for path in folder.glob("*.csv"))


def total_paid_out(path):
    """Return the sum of the successful Paid Out amounts in a bank statement."""
    total = 0.0
    for row in read_rows(path):
        text = row["Paid Out"].replace("₹", "").replace(",", "").strip()
        if row["Status"] == "SUCCESS" and text:
            total = total + float(text)
    return total


def write_rows(path, rows):
    """Write a list of dictionaries to a CSV with a header line."""
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def branch_report(in_path, out_path):
    """Read applications.csv and write a CSV with branch_id, applications, approved."""
    applications = {}
    approved = {}
    for row in read_rows(in_path):
        branch = int(row["branch_id"])
        applications[branch] = applications.get(branch, 0) + 1
        if row["status"] == "approved":
            approved[branch] = approved.get(branch, 0) + 1
    report = []
    for branch in sorted(applications):
        report.append({
            "branch_id": branch,
            "applications": applications[branch],
            "approved": approved.get(branch, 0),
        })
    write_rows(out_path, report)
