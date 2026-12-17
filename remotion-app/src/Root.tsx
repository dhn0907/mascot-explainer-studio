import React from 'react';
import { Composition } from 'remotion';
import { MascotExplainer } from './MascotExplainer';
import timings from './active_episode/timings.json';

const FPS = 30;

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="Mascot-Explainer"
      component={MascotExplainer}
      durationInFrames={Math.max(90, Math.ceil((timings.totalDuration || 48) * FPS))}
      fps={FPS}
      width={1080}
      height={1920}
    />
  );
};
