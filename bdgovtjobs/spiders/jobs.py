import scrapy

class JobsSpider(scrapy.Spider):
    name = "jobs"
    start_urls = ["https://bdgovtjob.net/category/all-jobs/"]
    page_count = 1
    max_pages = 6

    custom_settings = {
        'DEFAULT_REQUEST_HEADERS': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
            'Accept-Language': 'en-US,en;q=0.9',
        }
    }

    def parse(self, response):
        # Loop through each job article on the page
        for article in response.css("article"):

            yield {
                "title": article.css("h2.entry-title a::text").get(),
                "published_date": article.css("time.entry-date::text").get(),
                "deadline": article.css("div.job-deadline div.job-value::text").get() or "N/A",
            }

        # Follow next page up to max_pages
        if self.page_count < self.max_pages:
            next_page = response.css("a.next.page-numbers::attr(href)").get()
            if next_page:
                self.page_count += 1
                yield response.follow(next_page, callback=self.parse)