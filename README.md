# video-chapter-generator

Build YouTube-ready chapters from a simple list of timestamps and titles.

## Features
- Accepts seconds or MM:SS input lines
- Validates first chapter at 0:00 and ordering
- Warns on chapters shorter than 10 seconds
- No external dependencies

## Usage

```bash
python3 video_chapter_generator.py chapters.txt
python3 video_chapter_generator.py --help
```

## Tests

```bash
python3 -m unittest test_video_chapter_generator -v
```

## License

MIT
