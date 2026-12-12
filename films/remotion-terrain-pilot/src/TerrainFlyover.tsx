import React, {useEffect, useRef, useState} from 'react';
import {AbsoluteFill, continueRender, delayRender, interpolate, interpolateColors, useCurrentFrame, Easing} from 'remotion';
import maplibregl from 'maplibre-gl';
import elevData from './elev.json';
import pathData from './path.json';
// @ts-ignore
import {progress} from './camPath.mjs';
import 'maplibre-gl/dist/maplibre-gl.css';

export type TerrainProps = {tileUrl: string; title: string; subtitle: string};

const TOTAL = 300;
const EXAG = 1.7;

// Camera path: rim of the South Rim down to the Colorado River (positions come from path.json, found in CI).
const camPos = (f: number): [number, number] => {
  const p = progress(f / (TOTAL - 1));
  return [pathData.start[0] + (pathData.end[0] - pathData.start[0]) * p, pathData.start[1] + (pathData.end[1] - pathData.start[1]) * p];
};
// Looks down at the rim, levels out toward the horizon as the camera sinks into the gorge.
const camPitch = (f: number) => 38 + 22 * progress(f / (TOTAL - 1)); // 38 to 60 degrees: always looking at terrain, never at sky

export const TerrainFlyover: React.FC<TerrainProps> = ({tileUrl, title, subtitle}) => {
  const frame = useCurrentFrame();
  const box = useRef<HTMLDivElement>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);
  const [ready, setReady] = useState(false);
  const [bootHandle] = useState(() => delayRender('map boot', {timeoutInMilliseconds: 120000}));

  useEffect(() => {
    if (!box.current) return;
        const map = new maplibregl.Map({
      container: box.current,
      interactive: false,
      attributionControl: false,
      fadeDuration: 0,
      canvasContextAttributes: {preserveDrawingBuffer: true, antialias: true},
      center: pathData.start as [number, number], zoom: 11, pitch: 40, bearing: pathData.bearing,
      maxPitch: 80,
      style: {
        version: 8,
        sources: {
          dem: {type: 'raster-dem', tiles: [tileUrl], encoding: 'terrarium', tileSize: 256, maxzoom: 12},
        },
        layers: [
          {id: 'bg', type: 'background', paint: {'background-color': '#233349'}},
          {
            id: 'color', type: 'color-relief', source: 'dem',
            paint: {'color-relief-color': ['interpolate', ['linear'], ['elevation'],
              650, '#12385a', 900, '#2f6a7a', 1200, '#7a4a30', 1600, '#b86a30', 2000, '#e0a860', 2300, '#f2dfb4']},
          },
          {
            id: 'relief', type: 'hillshade', source: 'dem',
            paint: {
              'hillshade-exaggeration': 0.9,
              'hillshade-shadow-color': '#0a1018',
              'hillshade-highlight-color': '#f1d7a0',
              'hillshade-accent-color': '#b9793c',
              'hillshade-illumination-direction': 315,
              'hillshade-illumination-anchor': 'map',
            },
          },
        ],
        terrain: {source: 'dem', exaggeration: EXAG},
      } as maplibregl.StyleSpecification,
    });
    mapRef.current = map;
    map.resize();
    map.on('error', (e) => console.error('MAPERR', String((e as any).error?.message || e)));
    map.on('load', () => console.error('MAPLOAD'));
    map.once('idle', () => { setReady(true); continueRender(bootHandle); });
    return () => { map.remove(); mapRef.current = null; };
  }, [tileUrl, bootHandle]);

  useEffect(() => {
    const map = mapRef.current;
    if (!ready || !map) return;
    const h = delayRender(`frame ${frame}`, {timeoutInMilliseconds: 120000});
    const pos = camPos(frame);
    const alt = (elevData as {alt: number[]}).alt[Math.min(TOTAL - 1, frame)];
    const D = 2500, br = (pathData.bearing * Math.PI) / 180;
    const down = Math.tan(((90 - camPitch(frame)) * Math.PI) / 180); // pitch 0 = straight down
    const tgt: [number, number] = [pos[0] + (D * Math.sin(br)) / (111320 * Math.cos((pos[1] * Math.PI) / 180)), pos[1] + (D * Math.cos(br)) / 111320];
    map.jumpTo(map.calculateCameraOptionsFromTo(new maplibregl.LngLat(pos[0], pos[1]), alt, new maplibregl.LngLat(tgt[0], tgt[1]), alt - D * down));
    map.once('idle', () => { requestAnimationFrame(() => requestAnimationFrame(() => continueRender(h))); });
    map.triggerRepaint();
  }, [frame, ready]);

  // Text sits inside 8-80% of the height (y 154-1536); bottom 20% clear; right edge inside x=940.
  // Everything is fully visible on frame 0 (hook on the first frame).
  const elev = (elevData as {cum: number[]}).cum[Math.min(TOTAL - 1, frame)];
  const endPulse = interpolate(frame, [TOTAL - 50, TOTAL - 20], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.cubic)});
  const txt: React.CSSProperties = {position: 'absolute', left: 90, width: 850, color: '#fff3d6',
    fontFamily: 'Helvetica, Arial, sans-serif', textShadow: '0 3px 6px rgba(0,0,0,0.85), 0 0 28px rgba(0,0,0,0.7)'};
  const panel: React.CSSProperties = {position: 'absolute', left: 60, width: 880, borderRadius: 28,
    background: 'linear-gradient(180deg, rgba(8,14,22,0.90), rgba(8,14,22,0.84))'};
  return (
    <AbsoluteFill style={{background: '#16202e'}}>
      <div ref={box} style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920}} />
      <div style={{...panel, top: 200, height: 250}} />
      <div style={{...txt, top: 236, fontSize: 86, fontWeight: 800, letterSpacing: 3, lineHeight: 1.05, whiteSpace: 'nowrap'}}>{title}</div>
      <div style={{...txt, top: 352, fontSize: 46, fontWeight: 800, letterSpacing: 2, color: '#ffb866'}}>{subtitle}</div>
      <div style={{...panel, top: 1240, height: 280}} />
      <div style={{...txt, top: 1268, fontSize: 34, fontWeight: 700, letterSpacing: 4, color: '#ffb866'}}>DESCENT, SOUTH RIM TO RIVER</div>
      <div style={{...txt, top: 1312, fontSize: 132, fontWeight: 800, transformOrigin: 'left center',
        transform: `scale(${1 + 0.07 * endPulse})`, color: interpolateColors(endPulse, [0, 1], ['#fff3d6', '#ffd27a']),
        textShadow: endPulse > 0 ? `0 0 ${40 * endPulse}px rgba(255,190,90,${0.9 * endPulse}), 0 3px 6px rgba(0,0,0,0.85)` : txt.textShadow}}>{Math.round(elev).toLocaleString('en-US')} m</div>
      <div style={{...txt, top: 1482, fontSize: 24, letterSpacing: 2, color: '#c9b894', textShadow: 'none'}}>This route · NASA SRTM via AWS Terrain Tiles</div>
    </AbsoluteFill>
  );
};
