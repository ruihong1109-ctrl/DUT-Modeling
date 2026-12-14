// A read-only, offscreen playback test. No capture, display window or user controls.
#import <Foundation/Foundation.h>
#import <AVFoundation/AVFoundation.h>
#import <CoreMedia/CoreMedia.h>
#import <CoreVideo/CoreVideo.h>
#import <math.h>
#import <stdio.h>
static int fail(NSString *description) {
    fprintf(stderr,"CHECK FAILED %s\n",description.UTF8String);
    return 2;
}
static NSString *clock_string(CMTime v) {
    return [NSString stringWithFormat:@"%lld/%d",v.value,v.timescale];
}
int main(int argc, const char *argv[]) {
 @autoreleasepool {
    if(argc!=4) return 1;
    NSString *path=[NSString stringWithUTF8String:argv[1]];
    NSURL *url=[NSURL fileURLWithPath:path isDirectory:NO];
    AVURLAsset *asset=[AVURLAsset URLAssetWithURL:url options:@{AVURLAssetPreferPreciseDurationAndTimingKey:@(YES)}];
    int n_expected=atoi(argv[2]),chapter_expected=atoi(argv[3]);
    AVAssetTrack *video=[[asset tracksWithMediaType:AVMediaTypeVideo] firstObject];
    AVAssetTrack *sound=[[asset tracksWithMediaType:AVMediaTypeAudio] firstObject];
    if(!asset.playable||!asset.readable||!video||!sound) return fail(@"Track availability");
    CMTime wanted=CMTimeMake(n_expected,30);
    if(CMTimeCompare(asset.duration,wanted)!=0 || CMTimeCompare(video.timeRange.duration,wanted)!=0) return fail(@"Duration");
    if(fabs(video.nominalFrameRate-30.)>.0001) return fail(@"Rate");
    if(video.naturalSize.width!=1920 || video.naturalSize.height!=1080) return fail(@"Raster");
    NSArray<AVTimedMetadataGroup*> *chapters=[asset chapterMetadataGroupsBestMatchingPreferredLanguages:@[@"zh-Hans",@"zh",@"en",@"und"]];
    printf("ASSET %s %dx%d %.3f fps duration %s audio %s CHAPTERS %lu/%d\n",url.lastPathComponent.UTF8String, (int)video.naturalSize.width,(int)video.naturalSize.height,video.nominalFrameRate,clock_string(video.timeRange.duration).UTF8String,clock_string(sound.timeRange.duration).UTF8String,(unsigned long)chapters.count,chapter_expected);
    for (AVTimedMetadataGroup *g in chapters) {
       printf("CHAPTER %.6f %s\n",CMTimeGetSeconds(g.timeRange.start),g.items.firstObject.stringValue.UTF8String);
    }
    fflush(stdout);
    NSError *error=nil;
    AVAssetReader *reader=[[AVAssetReader alloc] initWithAsset:asset error:&error];
    if(error)return fail(error.description);
    NSDictionary *settings=@{(NSString *)kCVPixelBufferPixelFormatTypeKey:@(kCVPixelFormatType_420YpCbCr8BiPlanarVideoRange), (NSString *)kCVPixelBufferIOSurfacePropertiesKey:@{}};
    AVAssetReaderTrackOutput *decoded=[[AVAssetReaderTrackOutput alloc] initWithTrack:video outputSettings:settings];
    decoded.alwaysCopiesSampleData=NO;
    if(![reader canAddOutput:decoded])return fail(@"No compatible video decoder");
    [reader addOutput:decoded];
    if(![reader startReading])return fail(reader.error.description);
    int j=0,empty=0,bad=0,wrong=0;
    CFAbsoluteTime start=CFAbsoluteTimeGetCurrent(),prev=start;
    double slowest=0;int units=0;
    while(true) {
     @autoreleasepool {
      CMSampleBufferRef s=[decoded copyNextSampleBuffer];if(!s)break;
      CMTime pts=CMSampleBufferGetPresentationTimeStamp(s);
      if(CMTimeCompare(pts,CMTimeMake(j,30))!=0)bad++;
      CVPixelBufferRef f=CMSampleBufferGetImageBuffer(s);
      if(!f)empty++;
      else if(CVPixelBufferGetWidth(f)!=1920||CVPixelBufferGetHeight(f)!=1080||
              CVPixelBufferGetPlaneCount(f)!=2)wrong++;
      CFRelease(s);j++;
      if(j%300==0){
        double now=CFAbsoluteTimeGetCurrent();
        slowest=fmax(slowest,now-prev);prev=now;units++;
      }
      if(j%4500==0) {printf("DECODED %d / %d\n",j,n_expected);fflush(stdout);}
     }
    }
    double duration=CFAbsoluteTimeGetCurrent()-start;
    if(reader.status!=AVAssetReaderStatusCompleted)return fail(reader.error.description?:@"Reader stopped early");
    printf("AVFOUNDATION %d frames, %d sample-time mismatches, %d empty, %d wrong raster. Elapsed %.3f s, %.2f fps avg. %.2f fps lowest 300-frame average over %d blocks.\n",j,bad,empty,wrong,duration,j/duration,300./slowest,units);
    if(j!=n_expected || bad || wrong || empty)return fail(@"Unexpected decoded sample");
    AVAssetReader *ar=[[AVAssetReader alloc] initWithAsset:asset error:&error];
    if(error)return fail(error.description);
    AVAssetReaderTrackOutput *pcm=[[AVAssetReaderTrackOutput alloc] initWithTrack:sound outputSettings:@{AVFormatIDKey:@(kAudioFormatLinearPCM),AVLinearPCMBitDepthKey:@16,AVLinearPCMIsFloatKey:@NO,AVLinearPCMIsBigEndianKey:@NO,AVLinearPCMIsNonInterleaved:@NO}];
    pcm.alwaysCopiesSampleData=NO;
    if(![ar canAddOutput:pcm])return fail(@"No compatible audio decoder");
    [ar addOutput:pcm];
    if(![ar startReading])return fail(ar.error.description);
    int64_t samples=0;
    double hz=0;int ch=0;
    while(true){
     @autoreleasepool{
        CMSampleBufferRef buf=[pcm copyNextSampleBuffer];if(!buf)break;
        const AudioStreamBasicDescription *desc=CMAudioFormatDescriptionGetStreamBasicDescription(CMSampleBufferGetFormatDescription(buf));
        if(!desc) return fail(@"Missing audio stream description");
        hz=desc->mSampleRate;ch=desc->mChannelsPerFrame;
        samples+=CMSampleBufferGetNumSamples(buf);CFRelease(buf);
     }
    }
    printf("PCM %.0f Hz %d channels %lld samples. AVReader completed %d\n",hz,ch,samples,(int)(ar.status==AVAssetReaderStatusCompleted));
    if(hz!=48000 || ch!=2 || samples!=(int64_t)n_expected*1600 || ar.status!=AVAssetReaderStatusCompleted)return fail(@"Audio clock");
    return 0;
 }
}
