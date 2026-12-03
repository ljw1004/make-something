export const tapRippleRadius = 26;
export const dragContactRadius = 12;

export const tutorialGesture = `<svg viewBox="-20 -20 64 64">
      <circle class="tutorial-ripple" r="${tapRippleRadius}"/>
      <g class="tutorial-pointer">
        <circle class="tutorial-contact" r="${dragContactRadius}"/>
        <path class="tutorial-cursor" d="M0 0 0 27 7 20 13 33 19 30 13 18 23 18Z"/>
        <path class="tutorial-hand" transform="rotate(-18)" d="M-4 24V4a4 4 0 0 1 8 0v13c0-5 8-5 8 1v1c0-5 8-3 8 2v2c0-5 8-3 8 2v6c0 6-4 10-7 13H5c-4 0-7-2-9-5l-9-11c-3-4 2-8 5-5l4 4ZM4 17v8m8-6v7m8-3v5"/>
      </g>
    </svg>`;
