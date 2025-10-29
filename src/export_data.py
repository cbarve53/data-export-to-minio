import csv
import os
from datetime import datetime

def export_to_csv(data, out_dir, filename_prefix='github_repos'):
    """Exports repository data to a CSV file and returns local filepath and partition path.

    Partitioning strategy: by current date (YYYY/MM/DD). The file is written locally under out_dir
    and the partition path to use in object storage is returned (e.g. raw/2025/10/28/filename.csv).
    """
    today = datetime.utcnow()
    partition_path = os.path.join('raw', today.strftime('%Y'), today.strftime('%m'), today.strftime('%d'))
    os.makedirs(out_dir, exist_ok=True)
    filename = f"{filename_prefix}_{today.strftime('%Y%m%d_%H%M%S')}.csv"
    local_path = os.path.join(out_dir, filename)

    with open(local_path, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Name", "Full Name", "Stars", "Forks", "Language", "URL"])
        for repo in data:
            writer.writerow([
                repo.get("name"),
                repo.get("full_name"),
                repo.get("stargazers_count"),
                repo.get("forks_count"),
                repo.get("language"),
                repo.get("html_url")
            ])

    # object storage key (prefix + filename)
    object_key = f"{partition_path}/{filename}".replace('\\', '/')
    return local_path, object_key
