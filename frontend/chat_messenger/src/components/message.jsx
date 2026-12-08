import React from "react";
export default function Message({mess}) {
  return (
    <div className={`flex flex-col`}>
      {mess.username}
      <div className={`max-w-[75%] rounded-2xl px-4 py-2 text-sm break-words`} >
        {mess.message}
      </div>
    </div>
  );
}