# image-hash-crawler

**image-hash-crawler** is a prototype for hasing images online. The project processes **only image hashes** and does not store the original images. This is intended for research and educational purposes.

## Features

- **Web Crawling:** Traverse URLs to locate images.
- **Hash Extraction:** Generate cryptographic hashes of images without storing the files.

## How it Works

1. Input one or more URLs to crawl into .env.
2. Images on each page are processed for hashing.

## Safety & Ethics

- No images are saved — only hashes are processed.
- Users must comply with all applicable laws and regulations when deploying or testing.
- Intended strictly for research and educational purposes.

## Getting Started

```bash
# Build and run the crawler
./crawl
```
