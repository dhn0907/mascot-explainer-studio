export type OwlPose =
  | 'curious'
  | 'shocked'
  | 'pointing'
  | 'magnifier'
  | 'eureka'
  | 'sign'
  | 'warning'
  | 'gavel'
  | 'book'
  | 'thumbsup'
  | 'sad'
  | 'celebrate';
export type RhubarbCue = 'A' | 'B' | 'C' | 'D' | 'E' | 'F' | 'G' | 'H' | 'X';

export interface PhraseSpec {
  text: string;
  hl?: string[];
  pose?: OwlPose;
  pauseAfter?: number;
}

export interface SegmentConfig {
  id: string;
  type:
    | 'vs_first'
    | 'vs_second'
    | 'twist'
    | 'dual_platform'
    | 'four_step_flow'
    | 'listing_mockup'
    | 'split_compare'
    | 'cta_comment';
  pose: OwlPose;
  pause?: number;
  boost_db?: number;
  phrases: PhraseSpec[];
  visual: Record<string, any>;
}

export interface EpisodeConfig {
  id: string;
  channelName: string;
  channelHandle: string;
  channelTagline: string;
  voice?: string;
  voiceTempo?: number;
  bgmFile?: string;
  mascotPrefix?: string;
  signTextLines?: [string, string];
  segments: SegmentConfig[];
}
