import React from 'react';
import {Composition} from 'remotion';
import {Trailer} from './Trailer';
import edit from '../../edit.json';

export const Root: React.FC = () => (
  <Composition
    id="Trailer"
    component={Trailer}
    durationInFrames={Math.round(edit.length * edit.fps)}
    fps={edit.fps}
    width={1920}
    height={1080}
  />
);
