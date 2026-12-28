# Sound review across languages

The [local checker](../scripts/check_sound.py) reads aligned signed integer PCM WAVs. It reports possible gaps in isolated background tracks, exact silence leaks in the mix and onset offsets for shared sound events. Use it alongside [listening and playback review](../agent.md#restore-the-world-behind-the-dialogue). It cannot judge story intent, natural speech or the quality of a performance.

## Prepare the material

1. Verify the edit revision, picture rate, first presented picture, sample rate, track routing and selected language. Export one complete mix and one isolated post-automation background stem per version from the same timeline origin. Keep gain and channel layout unchanged. A voice can cover an entirely missing room.
2. Use local 16, 24 or 32 bit signed integer PCM WAV files supported by the installed Python wave reader. Do not reduce a floating-point master to integer just to prove zero. Use a suitable sample editor for that master. Check priming, trims and actual track selection separately for encoded delivery copies.
3. Define where the bed must continue, where reduced perspective is deliberate and where every mix channel must be exactly zero. Merge adjacent intervals of the same kind. Use the real sound map, including titles and credits. Do not derive the expected silences from the mix being tested.
4. If measuring sync, find an isolated, sharp physical event shared by the different dubs near the beginning, middle and end. Record its approved sound onset relative to picture. Allow for motivated distance or editorial delay. Avoid speech, score rhythm and busy windows.
5. Keep the map, filenames and reports in the private project. Review the script before running it. Use local files you control.

## Make a sound map

This example is a proposed four-second exercise at 24 fps. Each boundary is a zero-based picture frame. Ends are exclusive. All four audio files must contain 192000 sample frames each at 48 kHz. Replace the example values with the actual approved timing and measured thresholds.

```json
{
  "fps": "24",
  "frames": 96,
  "sample_rate": 48000,
  "quiet_db": -60,
  "gap_frames": 4,
  "regions": [
    [0, 36, "bed"],
    [36, 48, "quiet"],
    [48, 60, "silence"],
    [60, 96, "bed"]
  ],
  "anchors": [[6, 8, 10], [68, 70, 72], [84, 86, 88]],
  "onset_db": -12,
  "tolerance_samples": 48,
  "versions": {
    "en": {"mix": "en.wav", "bed": "en-background.wav"},
    "hi": {"mix": "hi.wav", "bed": "hi-background.wav"}
  }
}
```

| Setting | Meaning |
| --- | --- |
| `fps` | An exact string such as `24` or `30000/1001`. Frame boundaries use the first sample at or after that boundary. The full duration and protected silence edges must have exact integral sample positions. |
| `bed` | Each background channel should carry sound. The checker flags a continuous run of whole frames whose sample peaks stay at or below `quiet_db` dBFS for at least `gap_frames`. Choose both values after inspecting good room tone. |
| `quiet` | Preserve an intentional change of perspective. Neither sustained bed level nor exact zero is required here. Listen to the fade and return. |
| `silence` | Check every byte of the mix in that range. Report the first nonzero sample frame and channel in each affected region. Background stems may contain material muted in the final bus. |
| `anchors` | Each entry is [window start, expected onset, window end). Windows must be ordered and disjoint. The checker finds the first sample on any mix channel at or above `onset_db` dBFS. |
| `tolerance_samples` | Maximum accepted absolute onset offset per event. In this example, 48 sample frames at 48 kHz equal 1 ms. This is a fixture setting, not a universal mix standard. |
| `versions` | Label each version and give its separate mix and background paths relative to the map or as absolute paths. Compare the listed labels with all expected exports. |

Omit the anchors when no reliable transients exist. The report then leaves timing unchecked. Choose a gap duration no longer than the shortest region being tested. Exclude intentionally unused channels at the source by preparing a documented active-channel stem. Always review the original unmodified files for channel assignments.

## Run and interpret

From the reviewed checkout, provide the path to your private JSON file. The script prints JSON and does not edit the WAVs. The second command runs synthetic tests without any film media.

```sh
python3 scripts/check_sound.py /path/to/private/sound-map.json
python3 -m unittest discover -s tests -p test_check_sound.py -v
```

| Exit | Meaning | Next action |
| --- | --- | --- |
| 0 | No findings in the configured checks | Confirm the coverage flags, version labels and channel counts. Listen to every delivered language. |
| 1 | One or more candidates for review | Open the affected version, frame and channel. Check the original source and the decoded output. |
| 2 | Incomplete input or invalid command | Resolve missing files, invalid regions, wrong duration or format. Under no circumstances treat a missing report as a pass. |

Channel and sample indices start at zero. For a sample offset, divide by the sample rate and multiply by 1000 to get milliseconds. A negative value indicates an early threshold crossing. Use the region or event time to find the affected shot in the private edit.

- **Low background.** Listen with the voice muted. Check automation, the dialogue sidechain, short loops and mute states. An unrelated hum or isolated click can hide a problem. Shorter or partially silent frames may escape this detector.
- **Silence leak.** Solo the master returns and inspect reverb, tails, crossfades, dithering and codec alignment at both boundaries. Preserve the intended audible events outside the interval. Recheck the rebuilt export.
- **Missing onset.** Verify that a usable transient exists inside the window. A clipped window or a different mix level can move the threshold crossing. Inspect the waveform before moving any audio.
- **Onset offset.** Compare the entire series. Similar offsets suggest a common shift. A changing offset calls for inspection of sample conversion, timeline mapping and individual edits. The last measured offset minus the first describes the observed change. It cannot diagnose drift on its own. The value stays empty with fewer than two measured onsets.

For the exercise above, keep water audible under a spoken line, reduce the room deliberately at frame 36, protect frames 48 through 59 and restore the water at frame 60. Introduce one fault in a disposable version at a time. Mute the right background channel for four whole frames, introduce a single nonzero mix sample at index 119999, then move only the last shared effect. Expect a separate, localized finding for each change. Restore the control and confirm that the findings disappear.

After a repair, compare the actual mix, background, dialogue-free mix and final player output at matched levels. Store the version identifiers, threshold choices, report and listening notes with the exact cut. A technically clean stem can still be routed incorrectly in the finished mix.
