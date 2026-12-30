// S1E4 "Two Hundred Mouths": the full photo episode (data generated from episodes/the-world-below/s1e4/plan.py into s1e4.ts).
import React from "react";
import { PhotoEpisode } from "./engine";
import { EP_S1E4 } from "./s1e4";

export const S1E4_DUR = EP_S1E4.dur;
export const S1E4: React.FC = () => <PhotoEpisode ep={EP_S1E4} />;
