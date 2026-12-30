// S1E2 "The Shelter Below": the full photo episode (data generated from episodes/the-world-below/s1e2/plan.py into s1e2.ts).
import React from "react";
import { PhotoEpisode } from "./engine";
import { EP_S1E2 } from "./s1e2";

export const S1E2_DUR = EP_S1E2.dur;
export const S1E2: React.FC = () => <PhotoEpisode ep={EP_S1E2} />;
