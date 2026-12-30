// S1E3 "No Survivors": the full photo episode (data generated from episodes/the-world-below/s1e3/plan.py into s1e3.ts).
import React from "react";
import { PhotoEpisode } from "./engine";
import { EP_S1E3 } from "./s1e3";

export const S1E3_DUR = EP_S1E3.dur;
export const S1E3: React.FC = () => <PhotoEpisode ep={EP_S1E3} />;
