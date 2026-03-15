# BD Government Job Scraper 🇧🇩

A web scraper built with Python and Scrapy to collect government job listings
from [bdgovtjob.net](https://bdgovtjob.net/category/all-jobs/).

## 📌 What It Scrapes

| Field | Description |
|---|---|
| `title` | Full job title (Bengali + English) |
| `published_date` | Date the listing was posted |
| `deadline` | Application deadline (or `N/A` if not listed) |

## 🛠️ Built With

- Python 3
- [Scrapy](https://scrapy.org/)

## ⚙️ How to Run

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/bdgovtjobs.git
cd bdgovtjobs
```

### 2. Install dependencies
```bash
pip install scrapy
```

### 3. Run the spider
```bash
scrapy crawl jobs -o jobs.csv
```

This will scrape 6 pages of job listings and save the output to `jobs.csv`.

## 📁 Project Structure
```
bdgovtjobs/
├── bdgovtjobs/
│   ├── spiders/
│   │   └── jobs.py        # Main spider
│   ├── settings.py
│   ├── items.py
│   └── pipelines.py
├── scrapy.cfg
├── .gitignore
└── README.md
```

## 🔍 How It Works

1. The spider starts at the first page of the all-jobs category
2. CSS selectors extract the title, published date, and deadline from each job card
3. Custom request headers are used to avoid 403 blocking
4. Missing deadlines are handled gracefully with `"N/A"`
5. Pagination follows the "Next" button up to 6 pages

## ⚠️ Notes

- This scraper is built for educational purposes
- Please respect the website's `robots.txt` and do not overload the server
- Bengali text is handled natively and saved correctly in CSV