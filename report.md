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

## 5. Cloud and Virtual Machine Plan

### Recommended design

| Component | Recommended solution | Service model |
|---|---|---|
| Local storage | Keep the working CSV files and SQLite database on the lab computer. | Local storage |
| Cloud storage | Store a backup copy of the device records in an approved cloud drive. | SaaS |
| Linux testing | Use a separate Linux virtual machine for safely testing Linux tools. | IaaS if cloud-hosted; local virtualization if using VirtualBox on the lab computer. |

### Justification

Local storage provides quick access to the working device records. Cloud storage provides an additional backup in case local files are lost. A virtual machine provides an isolated environment for testing Linux tools without directly modifying the main computer.

### Security risks and mitigation

| Risk | Mitigation |
|---|---|
| Unauthorized access to cloud records | Restrict access to named accounts, use Viewer permissions and enable MFA. |
| Accidental deletion or ransomware | Maintain separate backups and use version history. |
| Unsafe Linux experiments affecting the main system | Use VM snapshots, fictional data and appropriate isolation. |

### File sharing demonstration

The fictional file `sharing_demo.txt` was shared with a named user using Viewer permission. After the demonstration, the user's access was removed.

Evidence:
- `evidence/10_cloud_viewer_access.png`
- `evidence/11_cloud_access_removed.png`

## 6. Problem faced, solution and improvement
**Problem I actually faced:** [Describe a real issue you encountered while completing this lab.]

**How I solved it:** [Write the exact steps you took.]

**What I would improve:** [Give one realistic improvement, such as a searchable device list, a real help-desk ticket form connected to a database, or scheduled backups.]
