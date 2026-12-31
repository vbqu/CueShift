# Subtitle Sync · CueShift

**Fix a late subtitle track or a slow drift without re-encoding your video.** Built by [vbqu](https://github.com/vbqu).

[Download CueShift](https://github.com/vbqu/subtitle-sync/archive/refs/heads/main.zip)

![CueShift showing two timing anchors and a local subtitle preview](preview.png)

## Which correction do I need?

| What you see | What to do |
| --- | --- |
| Every line arrives 750 ms late | Use **Shift all** and enter **-750**. |
| Every line arrives 300 ms early | Use **Shift all** and enter **300**. |
| The first line matches but the last is five seconds late | Use **Fix drift** and match two cue starts to their actual times. |
| Timing jumps after a missing scene | A single linear correction cannot fix an edited cut. |

## Match two points

Open a UTF-8 SRT file. Optionally open a local video supported by your browser. You can also use the illustrated demo without loading files.

1. Choose **Fix drift**. Select a cue near the beginning and another near the end. Use cues with clear speech starts.
2. Pause at the actual start of the first line and choose **Use playhead** underneath its target time. Repeat for the later line. You can also type times like `00:01:23.450`.
3. Check dialogue between the two points. Click a numbered row to jump to its adjusted start.
4. Save the adjusted captions as SRT or WebVTT. The original files stay unchanged.

The same linear transformation applies to every start and end, including cues outside the anchors. Results are rounded to the nearest millisecond. The two correction modes are independent. Cues ending at or before zero are omitted and negative starts are clipped to zero. Check the warning before exporting.

## Limits

Use standard SRT blocks up to 4 MB and 10,000 cues. Plain dialogue works best. The preview strips basic emphasis tags. Export preserves text, but does not translate advanced subtitle styling. Browser codecs determine which videos play. Audio analysis, transcription and automatic alignment are outside the scope of this tool.

The tests cover Czech text, multi-line cues, drift, negative shifts, WebVTT output and a mobile viewport. With FFmpeg and libvpx installed, the test also generates a short WebM and checks captions during playback.

## Install or use offline

Extract the [source ZIP](https://github.com/vbqu/subtitle-sync/archive/refs/heads/main.zip) and open **index.html** directly in a modern browser. No build step or runtime dependencies. The interface processes your files in memory. It makes no network requests.

On Windows, you can optionally run **Install.cmd** from the extracted folder to install a copy for your user and add a Start menu entry. The scripts are unsigned. To uninstall, delete these paths.

- `%LOCALAPPDATA%\Programs\CueShift`
- `%APPDATA%\Microsoft\Windows\Start Menu\Programs\CueShift.cmd`

## Run the tests

Use Python 3 and Playwright. The test runs the app offline in Chromium and updates preview.png. Set CHROMIUM to override the browser executable.

~~~sh
python -m pip install playwright
python -m playwright install chromium
python test.py
~~~

Tested in Chromium on Linux. Windows setup has not been tested on a Windows machine.

[MIT license](LICENSE) · [vbqu](https://github.com/vbqu)
