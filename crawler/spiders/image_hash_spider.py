import scrapy
import os
import hashlib


class ImageHashSpider(scrapy.Spider):
    name = "image_hash_spider"

    def start_requests(self):
        urls_list = os.environ.get("START_URLS", "")
        urls = [url.strip() for url in urls_list.split(",") if url.strip()]
        if not urls:
            raise ValueError("No start URLs provided in START_URLS")

        for url in urls:
            yield scrapy.Request(url=url, callback=self.parse_page)

    def parse_page(self, response):
        image_urls = response.css("img::attr(src)").getall()
        image_hashes = {}

        for image_url in image_urls:
            yield scrapy.Request(
                url=response.urljoin(image_url),
                callback=self.parse_image,
                meta={"page_hashes": image_hashes, "image_url": image_url},
            )

    def parse_image(self, response):
        image_hashes = response.meta["page_hashes"]
        image_url = response.meta["image_url"]

        image_bytes = response.body
        image_hash = hashlib.sha256(image_bytes).hexdigest()

        image_hashes[image_url] = image_hash

        yield image_hashes
