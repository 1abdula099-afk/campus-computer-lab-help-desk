# CS-117 Open-Ended Lab Report: Campus Computer Lab Help Desk

## 1. Design and reason for choices
I created a simple one-page help-desk website, a cleaned device CSV and SQLite queries, and a Python backup estimator. I chose a small design so that each required function is easy to test and demonstrate. The records are fictional, and the page reminds users not to share passwords or private information.

## 2. Browser evidence: HTTP 200 and 404
![Network panel showing successful and missing-resource requests](evidence/01_network_200_404.png)

The page and its stylesheet returned **200 OK**, meaning the server successfully found and returned those resources. I deliberately requested `/missing-demo.txt`, which returned **404 Not Found** because that particular resource does not exist. The 404 does not mean the server is down: the server responded to the request, but could not find the requested path.

## 3. Data-cleaning decisions and SQL results

| Issue in starter data | Decision | Reason |
|---|---|---|
| Extra spaces in ` desktop ` | Changed to `Desktop` | Removed leading/trailing spaces and standardized the device type. |
| Lowercase `active` | Changed to `Active` | Used consistent status capitalization. |
| `LAPTOP` / `printer` | Changed to `Laptop` / `Printer` | Standardized device-type capitalization. |
| Duplicate ID `D203` | Kept the complete `D203,Printer,Repair,Lab A` row; removed the incomplete duplicate | A device ID should identify one record. The retained row has a status; the duplicate does not. |
| Blank status in the duplicate row | Did not invent a status; removed that incomplete duplicate with the duplicate ID | There is no evidence for the missing status. |

**Query 1 — Devices needing repair:** 
| Device ID | Device Type | Assigned To |
|---|---|---|
| D203 | Printer | Lab A |
| D206 | Desktop | Bilal |

**Explanation:** This query identifies all devices whose status is Repair, helping lab staff identify devices that require maintenance.

**Screenshot:** `03_sql_repair_query.png`

**Query 2 — Device count by status:** 
| Status | Device Count |
|---|---:|
| Active | 3 |
| Repair | 2 |
| Spare | 1 |

**Explanation:** This query groups devices according to their status and counts the devices in each category.

**Screenshot:** `04_sql_status_count_query.png`

**Query 3 — Active laptops:** 
| Device ID | Assigned To |
|---|---|
| D201 | Ali |
| D204 | Hina |

**Explanation:** This query identifies laptops that are currently Active using two conditions joined by AND.

**Screenshot:** `05_sql_active_laptops_query.png`

## 4. Python test cases

| Test | Input | Predicted result | Actual result |
|---|---|---|---|
| Normal case | 3 files: 100 MB, 250 MB, 150 MB; storage 1 GB; speed 20 Mbps | Total 500 MB; available 1024 MB; backup fits; estimated time 200 seconds. | [Enter what your program displayed.] |
| Invalid-input case | Enter 0 and -5 for file size, then valid positive sizes; enter 0 for storage and a negative speed before entering valid positive values. | Each zero/negative value is rejected and the program asks again; calculations continue only after valid values. | [Enter what your program actually did.] |

**Own feature:** [After merging your branch, describe the low-space warning and report the test you ran to trigger it.]

## 5. Cloud and virtual-machine plan

| Location / service | What I would put there | Service model and reason |
|---|---|---|
| Local lab computer | Working CSV and SQLite database used during the lab | Local storage; quick access for staff. Access should be limited to authorized lab staff. |
| University-approved cloud drive | Encrypted/permission-controlled backup copy and the fictional sharing demonstration file | SaaS (the provider supplies a ready-to-use file-storage application). Share only with a named classmate as Viewer, then remove that access. |
| Isolated Linux virtual machine | Linux practice and testing with no real student records | IaaS if the university provides a hosted VM; the provider supplies virtual computing infrastructure. A locally hosted VirtualBox VM is local virtualization, not a hosted cloud service. |

| Risk | Reduction |
|---|---|
| Unauthorized access to cloud files | Share with named accounts only, use Viewer permission, enable multi-factor authentication where available, and remove access after the demonstration. |
| Accidental deletion or ransomware | Keep a separate backup/version history and test that a backup can be restored. |
| Unsafe Linux experiments affecting the main computer | Use a VM snapshot, avoid real records, and use an isolated/NAT network unless the lab requires otherwise. |

**Sharing evidence:** [Add the actual evidence of Viewer access and, if requested by your instructor, the access-removal confirmation.]

## 6. Problem faced, solution and improvement
**Problem I actually faced:** [Describe a real issue you encountered while completing this lab.]

**How I solved it:** [Write the exact steps you took.]

**What I would improve:** [Give one realistic improvement, such as a searchable device list, a real help-desk ticket form connected to a database, or scheduled backups.]
