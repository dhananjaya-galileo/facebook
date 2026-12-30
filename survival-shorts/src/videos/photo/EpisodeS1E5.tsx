// S1E5 "Daylight": the full photo episode (data generated from episodes/the-world-below/s1e5/plan.py into s1e5.ts).
import React from "react";
import { PhotoEpisode } from "./engine";
import { EP_S1E5 } from "./s1e5";

export const S1E5_DUR = EP_S1E5.dur;
export const S1E5: React.FC = () => <PhotoEpisode ep={EP_S1E5} />;
