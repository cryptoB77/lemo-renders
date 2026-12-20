export const LIGHTS = {
    day: {
        az: 75,
        el: 48,
        lit: [
            1.58,
            1.5,
            1.33
        ],
        shade: [
            0.3,
            0.29,
            0.36
        ],
        lift: [
            0.05,
            0.06,
            0.11
        ],
        lambert: 0.35,
        sideK: 0.84,
        term: 0.2,
        charTint: [
            1.0,
            0.94,
            0.92
        ],
        charShade: 0.86,
        charGrad: 0.07,
        bodyGrad: 0.2,
        sideTint: [
            0.92,
            0.90,
            0.96
        ],
        blob: [
            0.62,
            0.58,
            0.58
        ],
        actorShadow: false,
        top: "#3e7fd2",
        hor: "#b8d0ec",
        skyCurve: [
            0.0,
            0.5,
            0.6
        ],
        fog: "#b8d0ec",
        fogNear: 25,
        fogFar: 300,
        sunDisc: "#000000",
        sunCol: "#fff3e0",
        sunI: 2.8,
        sky: "#dcecff",
        ground: "#b49a78",
        hemiI: 0.55,
        bias: -0.00025,
        normalBias: 0.015
    },
    golden: {
        az: 6,
        el: 7,
        lit: [
            1.5,
            0.68,
            0.24
        ],
        shade: [
            0.15,
            0.15,
            0.3
        ],
        lift: [
            0.04,
            0.06,
            0.17
        ],
        lambert: 0.35,
        sideK: 0.82,
        term: 0.07,
        charTint: [
            1.0,
            0.78,
            0.56
        ],
        charShade: 0.88,
        charGrad: 0.1,
        bodyGrad: 0.25,
        sideTint: [
            0.85,
            0.80,
            0.95
        ],
        blob: [
            0.75,
            0.74,
            0.9
        ],
        actorShadow: true,
        top: "#6a4f8c",
        hor: "#ffd08a",
        skyCurve: [
            0.05,
            0.6,
            1.0
        ],
        fog: "#efb489",
        fogNear: 50,
        fogFar: 380,
        sunDisc: "#ffcf9e",
        sunCol: "#ffab5e",
        sunI: 5.5,
        sky: "#d8b0b8",
        ground: "#8a6a60",
        hemiI: 0.5,
        bias: -0.0006,
        normalBias: 0.03
    }
};
export const LOOK = {
    day: {
        sky: {
            c: [
                "#b8d0ec",
                "#9cbfea",
                "#6a9fe0",
                "#4f8cdb",
                "#3373cc"
            ],
            e: [
                0,
                3,
                8,
                16,
                40
            ]
        },
        water: {
            near: "#22a7b6",
            mid: "#167fb2",
            far: "#1a5596",
            crest: "#7ddfe8",
            trough: "#0e4a80",
            glint: "#ffffff",
            shade: [
                0.5,
                0.56,
                0.72
            ]
        },
        cloud: {
            lit: "#fbf8f1",
            mid: "#e1e5f3",
            shade: "#c3cbe9"
        },
        bounce: [
            0,
            0,
            0
        ],
        sat: 1.08
    },
    golden: {
        sky: {
            c: [
                "#ffc47c",
                "#f7ae78",
                "#e8967c",
                "#c4848e",
                "#8a6f8a"
            ],
            e: [
                0,
                4,
                10,
                20,
                40
            ]
        },
        water: {
            near: "#1e3a6e",
            mid: "#355f96",
            far: "#d4a48e",
            crest: "#d9a088",
            trough: "#16294f",
            glint: "#ffe2b0",
            shade: [
                0.42,
                0.46,
                0.72
            ]
        },
        cloud: {
            lit: "#ffd2a8",
            mid: "#f2a08f",
            shade: "#a98fc4"
        },
        bounce: [
            0.04,
            0.02,
            0.0
        ],
        sat: 1.1
    }
};

// ---- night-blue preset (mystery / explanation beats) and interior (warm lamp, no sky) ----
LIGHTS.night = { ...LIGHTS.day, az: 60, el: 35,
  lit: [0.36, 0.48, 0.92], shade: [0.08, 0.1, 0.24], lift: [0.03, 0.04, 0.12], sideK: 0.8,
  charTint: [0.78, 0.86, 1.0], charShade: 0.84, sideTint: [0.8, 0.84, 1.0],
  blob: [0.6, 0.62, 0.8], top: "#101c3f", hor: "#2c4a7c", fog: "#22365e", fogNear: 20, fogFar: 220,
  sunCol: "#9fb8ff", sunI: 1.6, sky: "#5a6fa8", ground: "#2a2a44" };
LIGHTS.lamp = { ...LIGHTS.golden, az: 70, el: 30, lit: [1.45, 1.05, 0.62], shade: [0.22, 0.18, 0.3], lift: [0.05, 0.05, 0.12],
  charTint: [1.0, 0.88, 0.74], actorShadow: false, fog: "#3a2a24", fogNear: 30, fogFar: 160 };
LOOK.night = { ...LOOK.day, sky: { c: ["#24406e", "#1b3461", "#142a52", "#0f2045", "#08142e"], e: [0, 3, 8, 16, 40] },
  cloud: { lit: "#6f86ba", mid: "#56699c", shade: "#3c4a7a" }, sat: 0.85 };
LOOK.lamp = { ...LOOK.golden, sat: 1.05 };
