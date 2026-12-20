        // Split 32-bit products across alternating lanes, then interleave
        // the high halves. Only hits are kept in the index buffer.
        const auto high=_mm512_setr_epi32(1,17,3,19,5,21,7,23,9,25,11,27,13,29,15,31);
        alignas(64) uint32_t pos[1024];
        for(int base=begin/16;base*16<end;base+=64){
            int used=0;
            for(int group=base;group<std::min(base+64,(end+15)/16);group++){
                const auto &v=packs[group];
                const auto x=_mm512_add_epi32(_mm512_mullo_epi32(m,_mm512_load_si512(v.a)),_mm512_load_si512(v.b));
                unsigned mask=_mm512_cmplt_epu32_mask(x,_mm512_load_si512(v.end));
                if(group==begin/16)mask&=65535u<<(begin%16);
                if(group==end/16)mask&=(1u<<(end%16))-1;
                const auto q=_mm512_load_si512(v.q);
                auto even=_mm512_mul_epu32(x,q);
                auto odd=_mm512_mul_epu32(_mm512_srli_epi64(x,32),_mm512_srli_epi64(q,32));
                auto both=_mm512_permutex2var_epi32(even,high,odd);
                _mm512_storeu_si512(pos+used,_mm512_maskz_compress_epi32(mask,both));
                used+=__builtin_popcount(mask);
            }
            for(int i=0;i<used;i++){
                assert(pos[i]<(unsigned)cells);
                strike[pos[i]]=1;
            }
        }
