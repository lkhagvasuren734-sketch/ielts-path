/** Silence before every IELTS listening recording, so that the listener is ready for the first words. */
export const LEAD_IN_SECONDS = 3;

let silence: string | null = null;

/** A silent WAV (8 kHz, 8-bit, mono), made once in the browser. */
function silenceUrl() {
  if (silence) return silence;
  const rate = 8000, n = rate * LEAD_IN_SECONDS;
  const buf = new ArrayBuffer(44 + n);
  const v = new DataView(buf);
  const str = (at: number, s: string) => { for (let i = 0; i < s.length; i++) v.setUint8(at + i, s.charCodeAt(i)); };
  str(0, "RIFF"); v.setUint32(4, 36 + n, true); str(8, "WAVEfmt ");
  v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
  v.setUint32(24, rate, true); v.setUint32(28, rate, true); v.setUint16(32, 1, true); v.setUint16(34, 8, true);
  str(36, "data"); v.setUint32(40, n, true);
  new Uint8Array(buf, 44).fill(128); // 128 is silence in 8-bit audio
  silence = URL.createObjectURL(new Blob([buf], { type: "audio/wav" }));
  return silence;
}

/**
 * Plays the silence on `audio` and resolves when it ends. Then play the recording on the same element.
 *
 * It is real (silent) audio and not a timer because Safari only allows sound that starts from a click: call this
 * directly in the click handler, before any await, and the element and the browser voice stay allowed afterwards.
 * If the element is paused during the silence (the student left the page), the promise never resolves.
 */
export function playLeadIn(audio: HTMLAudioElement): Promise<void> {
  window.speechSynthesis?.speak(new SpeechSynthesisUtterance(""));
  return new Promise((resolve) => {
    const wait = () => { audio.onended = audio.onerror = null; setTimeout(resolve, LEAD_IN_SECONDS * 1000); };
    audio.onended = () => { audio.onended = audio.onerror = null; resolve(); };
    audio.onerror = wait;
    audio.src = silenceUrl();
    audio.play().catch((e: DOMException) => {
      if (e.name === "NotAllowedError") wait(); // AbortError means paused on purpose; a load error goes to onerror
    });
  });
}
