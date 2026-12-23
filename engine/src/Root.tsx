import { Composition, CalculateMetadataFunction } from "remotion";
import { FactsUz } from "./FactsUz";
import { WonderBuddies } from "./WonderBuddies";
import { FPS, VideoProps } from "./types";
import sample from "./sample-props.json";

const calc: CalculateMetadataFunction<VideoProps> = ({ props }) => ({
  durationInFrames: Math.max(1, Math.ceil(props.duration * FPS)),
});

export const RemotionRoot = () => (
  <>
    <Composition id="FactsUz" component={FactsUz} width={1080} height={1920} fps={FPS}
      durationInFrames={300} defaultProps={sample as VideoProps} calculateMetadata={calc} />
    <Composition id="FactsEn" component={FactsUz} width={1080} height={1920} fps={FPS}
      durationInFrames={300} defaultProps={sample as VideoProps} calculateMetadata={calc} />
    <Composition id="WonderBuddies" component={WonderBuddies} width={1080} height={1920} fps={FPS}
      durationInFrames={300} defaultProps={sample as VideoProps} calculateMetadata={calc} />
  </>
);
