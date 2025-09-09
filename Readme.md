Ubuntu Image Fetcher

A simple, mindful Python tool for fetching images from the web.  
It respects the principles of **community, sharing, and practicality** by safely downloading and organizing images.

---

# Features
- Download one or more images from URLs
- Automatically creates a `Fetched_Images/` folder
- Checks HTTP headers before saving:
  - Ensures content is actually an image
  - Skips very large files (>10 MB)
- Prevents duplicate downloads using file hashes
- Handles errors gracefully (bad URLs, timeouts, etc.)
- Clear and respectful terminal messages

---

# Requirements
- Python 3.7+
- Install dependencies with:

```bash
pip install requests


